"""§4: the N+1 pattern through an ORM (SQLAlchemy 2.0), at several client-to-database round-trip times.

One request = "show a user's 10 latest orders with their items". The users are ordinary users with at least 10
orders, so every request touches exactly 10 orders. Four ways to load the same data:

    lazy        the ORM default (lazy="select"): 1 query for the orders, then 1 per order the first time .items
                is touched -> 11 statements
    selectin    selectinload(Order.items): 1 query for the orders, 1 for all their items (WHERE order_id IN ...)
    joined      joinedload(Order.items): 1 query, orders LEFT OUTER JOIN items
    raw join    one hand-written SQL statement through the same connection

`tc netem` delays every packet the server sends by RTT ms (common.set_rtt), so each round trip gains RTT. RTT 0 is
localhost; 0.5 to 2 ms is a database in the same cloud region; 5 ms is across a metro area.

Output: nplus1.csv (one row per request), nplus1-pgss.txt (what pg_stat_statements saw for the lazy run at RTT 0).
Run:  python nplus1.py   (about 3 minutes)
"""
import csv
import datetime
import os
import random
import time

from sqlalchemy import ForeignKey, create_engine, event, select, text
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, joinedload, mapped_column, relationship, selectinload

import common

HERE = os.path.dirname(os.path.abspath(__file__))
RTTS = [0, 0.5, 1, 2, 5]
REQS = 200


class Base(DeclarativeBase):
    pass


class Order(Base):
    __tablename__ = "orders"
    order_id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int]
    status: Mapped[str]
    total: Mapped[float]
    created_at: Mapped[datetime.datetime]
    items: Mapped[list["OrderItem"]] = relationship(order_by="OrderItem.line_no")   # lazy="select" is the default


class OrderItem(Base):
    __tablename__ = "order_items"
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.order_id"), primary_key=True)
    line_no: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int]
    qty: Mapped[int]
    price: Mapped[float]


RAW = text("""SELECT o.order_id, o.status, o.total, o.created_at, i.line_no, i.product_id, i.qty, i.price
              FROM (SELECT * FROM orders WHERE user_id = :u ORDER BY created_at DESC LIMIT 10) o
              JOIN order_items i USING (order_id) ORDER BY o.created_at DESC, i.line_no""")


def request(session, uid, how):
    if how == "raw join":
        return len(session.execute(RAW, {"u": uid}).all())
    q = select(Order).where(Order.user_id == uid).order_by(Order.created_at.desc()).limit(10)
    if how == "selectin":
        q = q.options(selectinload(Order.items))
    elif how == "joined":
        q = q.options(joinedload(Order.items))
    orders = session.scalars(q).unique().all()
    return sum(len(o.items) for o in orders)          # touching .items is what fires the lazy loads


def main():
    common.start()
    with common.connect() as c:
        users = [r[0] for r in c.execute(
            "SELECT user_id FROM orders WHERE user_id > 20 GROUP BY 1 HAVING count(*) >= 10 ORDER BY 1")]
    print(f"{len(users)} ordinary users with >= 10 orders")
    rng = random.Random(7)
    engine = create_engine(f"postgresql+psycopg://postgres:pg@127.0.0.1:{common.PORT}/shop")
    stmts = {"n": 0}

    @event.listens_for(engine, "before_cursor_execute")
    def count(*a):
        stmts["n"] += 1

    out = []
    try:
        for rtt in RTTS:
            common.set_rtt(rtt)
            with engine.connect() as conn:                       # measure the bare round trip at this setting
                t = []
                for _ in range(50):
                    t0 = time.perf_counter()
                    conn.execute(text("SELECT 1"))
                    t.append((time.perf_counter() - t0) * 1e3)
                print(f"RTT {rtt} ms: SELECT 1 median {sorted(t)[25]:.3f} ms")
            for how in ["lazy", "selectin", "joined", "raw join"]:
                if rtt == 0 and how == "lazy":
                    with common.connect() as c:
                        c.execute("SELECT pg_stat_statements_reset()")
                sample = rng.sample(users, REQS)
                with Session(engine) as s:
                    request(s, sample[0], how)                   # warm the connection and the ORM's caches
                    for uid in sample:
                        s.expunge_all()                          # no identity-map reuse between requests
                        stmts["n"] = 0
                        t0 = time.perf_counter()
                        n_items = request(s, uid, how)
                        dt = (time.perf_counter() - t0) * 1e3
                        out.append((rtt, how, round(dt, 3), stmts["n"], n_items))
                        s.rollback()
                if rtt == 0 and how == "lazy":
                    with common.connect() as c, open(os.path.join(HERE, "nplus1-pgss.txt"), "w") as f:
                        f.write(f"pg_stat_statements after {REQS} lazy-loading requests at RTT 0\n\n")
                        for r in c.execute("""SELECT calls, round(total_exec_time::numeric, 2) AS total_ms,
                                                     round(mean_exec_time::numeric, 4) AS mean_ms, rows,
                                                     left(regexp_replace(query, '\\s+', ' ', 'g'), 150)
                                              FROM pg_stat_statements
                                              WHERE query ~* 'order_items|FROM orders' ORDER BY calls DESC"""):
                            f.write(f"calls={r[0]:>5}  total={r[1]:>8} ms  mean={r[2]:>7} ms  rows={r[3]:>6}  "
                                    f"{r[4]}\n")
                rows = [o for o in out if o[0] == rtt and o[1] == how]
                lat = sorted(o[2] for o in rows)
                print(f"  {how:<9} p50 {lat[len(lat) // 2]:8.2f} ms   statements/request "
                      f"{sum(o[3] for o in rows) / len(rows):.1f}   items/request {sum(o[4] for o in rows) / len(rows):.1f}")
    finally:
        common.set_rtt(0)
    with open(os.path.join(HERE, "nplus1.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rtt_ms", "strategy", "latency_ms", "statements", "items"])
        w.writerows(out)


if __name__ == "__main__":
    main()
