"""Shared helpers for the M03 Ch4 §1 experiments: start the PostgreSQL 18 container, load the shop schema, connect,
shape the network, drop caches.

The container is `dist-pg18` from Ch3 §4 (postgres:18 plus iproute2, Dockerfile.pg in ../../../03-nosql/diagrams/
04-dist-data/), so `tc netem` can delay the database's replies. The client is this Python process on the host; it
reaches the server through a published port, and the server's replies leave through the container's eth0 towards the
Docker bridge gateway. `set_rtt(ms)` delays every packet leaving eth0 by `ms`, so each client round trip gains `ms`.

The schema is a small shop:
    users        100,000 rows   20 of them are "power users" (business accounts) with 20,000 orders each
    products      10,000 rows   20 categories
    orders     ~1,000,000 rows  index on (user_id, created_at)
    order_items ~3,000,000 rows primary key (order_id, line_no); NO index on product_id  <- the missing index
"""
import subprocess
import time

import psycopg

NAME = "eff-pg"
PORT = 55601
DSN = f"host=127.0.0.1 port={PORT} user=postgres password=pg dbname=shop"
SETTINGS = [
    "shared_buffers=1GB",
    "shared_preload_libraries=pg_stat_statements,auto_explain",
    "pg_stat_statements.track=top",
    "pg_stat_statements.max=10000",
    "track_io_timing=on",
    "max_wal_size=8GB",
    "log_min_duration_statement=100",       # the classic slow-query log, 100 ms
    "auto_explain.log_min_duration=250",    # plans of statements slower than 250 ms
    "auto_explain.log_analyze=on",
    "auto_explain.log_buffers=on",
    "auto_explain.log_timing=off",          # per-node timing off: see the observer-effect experiment
    "auto_explain.log_format=text",
]


def sh(cmd, check=True):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"{cmd}\n{r.stdout}\n{r.stderr}")
    return r.stdout.strip()


def start(fresh=False):
    """Start the server (create it if needed). fresh=True removes any old container first."""
    if fresh:
        sh(f"docker rm -f {NAME}", check=False)
    if not sh(f"docker ps -aq -f name=^{NAME}$"):
        opts = " ".join(f"-c {s}" for s in SETTINGS)
        sh(f"docker run -d --name {NAME} --cap-add NET_ADMIN --shm-size=2g -p {PORT}:5432 "
           f"-e POSTGRES_PASSWORD=pg dist-pg18 {opts}")
    else:
        sh(f"docker start {NAME}")
    wait_ready()


def wait_ready():
    for _ in range(120):
        try:
            with psycopg.connect(DSN.replace("dbname=shop", "dbname=postgres"), connect_timeout=2) as c:
                c.execute("select 1")
                return
        except Exception:
            time.sleep(0.5)
    raise RuntimeError("server did not come up")


def restart():
    """Restart PostgreSQL: empties shared buffers. The OS page cache on the host is untouched."""
    sh(f"docker restart {NAME}")
    wait_ready()


def drop_os_cache():
    """Drop the host kernel's page cache (needs a privileged container; affects the whole laptop, harmlessly)."""
    sh("docker run --rm --privileged dist-pg18 sh -c 'sync; echo 3 > /proc/sys/vm/drop_caches'")


def connect(**kw):
    return psycopg.connect(DSN, autocommit=True, **kw)


def set_rtt(ms):
    """Add `ms` of delay to every packet the server sends, so each client round trip gains `ms`. 0 removes it."""
    sh(f"docker exec {NAME} tc qdisc del dev eth0 root", check=False)
    if ms > 0:
        sh(f"docker exec {NAME} tc qdisc add dev eth0 root netem delay {ms}ms")


LOAD_SQL = """
DROP TABLE IF EXISTS order_items, orders, products, users;
SELECT setseed(0.42);
CREATE TABLE users (
    user_id    bigint PRIMARY KEY,
    email      text NOT NULL,
    name       text NOT NULL,
    created_at timestamptz NOT NULL
);
INSERT INTO users
SELECT i, 'user' || i || '@example.com', 'User ' || i, now() - (random() * interval '1000 days')
FROM generate_series(1, 100000) i;

CREATE TABLE products (
    product_id int PRIMARY KEY,
    category   text NOT NULL,
    name       text NOT NULL,
    price      numeric(10,2) NOT NULL
);
INSERT INTO products
SELECT i, 'category-' || lpad((i % 20)::text, 2, '0'), 'Product ' || i, round((5 + random() * 195)::numeric, 2)
FROM generate_series(1, 10000) i;

CREATE TABLE orders (
    order_id   bigint PRIMARY KEY,
    user_id    bigint NOT NULL REFERENCES users,
    status     text NOT NULL,
    total      numeric(12,2) NOT NULL,
    created_at timestamptz NOT NULL
);
-- 600,000 orders spread over the 100,000 ordinary users, then 20 power users with 20,000 each
INSERT INTO orders
SELECT i, 21 + floor(random() * 99980)::bigint,
       (ARRAY['paid','shipped','delivered','cancelled'])[1 + floor(random() * 4)::int],
       0, now() - (random() * interval '730 days')
FROM generate_series(1, 600000) i;
INSERT INTO orders
SELECT 600000 + i, 1 + (i % 20),
       (ARRAY['paid','shipped','delivered','cancelled'])[1 + floor(random() * 4)::int],
       0, now() - (random() * interval '730 days')
FROM generate_series(1, 400000) i;

CREATE TABLE order_items (
    order_id   bigint NOT NULL REFERENCES orders,
    line_no    int NOT NULL,
    product_id int NOT NULL REFERENCES products,
    qty        int NOT NULL,
    price      numeric(10,2) NOT NULL,
    PRIMARY KEY (order_id, line_no)
);
INSERT INTO order_items
SELECT o.order_id, l, 1 + floor(random() * 10000)::int, 1 + floor(random() * 3)::int, 0
FROM orders o, LATERAL generate_series(1, 1 + floor(random() * 5)::int + 0 * o.order_id::int) l;  -- the outer reference makes it run per order
UPDATE order_items oi SET price = p.price FROM products p WHERE p.product_id = oi.product_id;
UPDATE orders o SET total = s.t FROM (SELECT order_id, sum(qty * price) t FROM order_items GROUP BY 1) s
WHERE s.order_id = o.order_id;

CREATE INDEX orders_user_created ON orders (user_id, created_at);
VACUUM (ANALYZE) users, products, orders, order_items;
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;
CREATE EXTENSION IF NOT EXISTS pg_buffercache;
"""


def load():
    with psycopg.connect(DSN.replace("dbname=shop", "dbname=postgres"), autocommit=True) as c:
        if not c.execute("select 1 from pg_database where datname='shop'").fetchone():
            c.execute("CREATE DATABASE shop")
    with connect() as c:
        t = time.time()
        for stmt in LOAD_SQL.split(";\n"):
            if stmt.strip():
                c.execute(stmt)
        print(f"loaded in {time.time() - t:.0f} s")
        for r in c.execute("""select relname, n_live_tup, pg_size_pretty(pg_total_relation_size(relid))
                              from pg_stat_user_tables order by relname"""):
            print(r)


if __name__ == "__main__":
    start(fresh=True)
    load()
