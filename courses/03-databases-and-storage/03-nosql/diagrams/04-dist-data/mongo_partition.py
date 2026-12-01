"""§3 and §4 of M03 Ch3 §4: a three-node MongoDB 8.2 replica set (m1 primary, m2, m3), with the network shaped by tc.

Parts (each prints a block of mongo-out.txt; part A also writes mongo-latency.csv for Figure 2):
  A  latency of one insert with w:1 and w:"majority", and of one read with readConcern local, majority and
     linearizable, at round-trip times 0, 2 and 70 ms between the nodes
  B  network partition: cut m1 (the primary) off from m2 and m3 for 40 s while one client keeps writing to m1 with
     w:1 and another with w:"majority"; time the election; read from both sides; heal; count what survived

    docker build -t dist-mongo82 -f Dockerfile.mongo .
    python mongo_partition.py     # about 4 minutes
"""
import csv
import statistics
import threading
import time

from pymongo import MongoClient, ReadPreference, WriteConcern
from pymongo.errors import PyMongoError
from pymongo.read_concern import ReadConcern

from net import NET, ensure_network, sh, shape, shape_all, wait_for

NODES = ["m1", "m2", "m3"]
PORT = {"m1": 57011, "m2": 57012, "m3": 57013}
RTTS = [0, 2, 70]


def client(node, **kw):
    return MongoClient(f"mongodb://localhost:{PORT[node]}/?directConnection=true", serverSelectionTimeoutMS=2000,
                       socketTimeoutMS=5000, **kw)


def hello(node):
    try:
        return client(node).admin.command("hello")
    except PyMongoError:
        return {}


def primary():
    for n in NODES:
        if hello(n).get("isWritablePrimary"):
            return n
    return None


def start_set():
    ensure_network()
    sh("docker rm -f " + " ".join(NODES), check=False)
    for n in NODES:
        sh(f"docker run -d --name {n} --hostname {n} --network {NET} --cap-add NET_ADMIN -p {PORT[n]}:27017 "
           f"dist-mongo82 --replSet rs0 --bind_ip_all")
    wait_for(lambda: client("m1").admin.command("ping"))
    cfg = ("{_id: 'rs0', members: [{_id: 0, host: 'm1:27017', priority: 2}, {_id: 1, host: 'm2:27017'}, "
           "{_id: 2, host: 'm3:27017'}]}")
    sh(f"docker exec m1 mongosh --quiet --eval \"rs.initiate({cfg})\"")
    wait_for(lambda: primary() == "m1", timeout=90)
    wait_for(lambda: all(hello(n).get("secondary") for n in ("m2", "m3")), timeout=90)


def lat(fn, n):
    for _ in range(5):
        fn()
    xs = []
    for _ in range(n):
        t = time.perf_counter()
        fn()
        xs.append((time.perf_counter() - t) * 1e3)
    return statistics.median(xs)


def part_a():
    print("\n== A. one insert / one read by _id on the primary, p50 ms")
    db = client("m1").test
    db.drop_collection("a")
    db.a.insert_one({"_id": 0, "v": 0}, )
    rows = []
    for rtt in RTTS:
        shape_all(NODES, rtt / 2)
        time.sleep(2)
        n = 300 if rtt < 10 else 40
        k = [1000 * rtt]
        for name, coll, op in (
            ("insert w:1", db.a.with_options(write_concern=WriteConcern(w=1)), "w"),
            ("insert w:majority", db.a.with_options(write_concern=WriteConcern(w="majority")), "w"),
            ("read local", db.a.with_options(read_concern=ReadConcern("local")), "r"),
            ("read majority", db.a.with_options(read_concern=ReadConcern("majority")), "r"),
            ("read linearizable", db.a.with_options(read_concern=ReadConcern("linearizable")), "r"),
        ):
            def f(coll=coll, op=op):
                if op == "w":
                    k[0] += 1
                    coll.insert_one({"_id": 10_000_000 + k[0]})
                else:
                    coll.find_one({"_id": 0})
            p50 = lat(f, n)
            rows.append([rtt, name, round(p50, 3)])
            print(f"RTT {rtt:>3} ms  {name:<18} p50 {p50:8.3f}")
    shape_all(NODES, 0)
    with open("mongo-latency.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["rtt_ms", "operation", "p50_ms"])
        w.writerows(rows)


def part_b(seconds=40.0):
    print("\n== B. partition: m1 (primary) cut off from m2 and m3")
    db = client("m1").test
    db.drop_collection("b")
    db.b.insert_one({"_id": "counter", "v": 0})          # w:majority is the default
    acked = {"w1": [], "wmaj": []}
    failed = {"w1": 0, "wmaj": 0}
    stop = threading.Event()

    def writer(kind):
        wc = WriteConcern(w=1) if kind == "w1" else WriteConcern(w="majority", wtimeout=1000)
        coll = client("m1").test.b.with_options(write_concern=wc)
        i = 0
        while not stop.is_set():
            i += 1
            try:
                coll.insert_one({"_id": f"{kind}-{i}"})
                acked[kind].append((time.time(), f"{kind}-{i}"))
            except PyMongoError:
                failed[kind] += 1
            time.sleep(0.01)

    th = [threading.Thread(target=writer, args=(k,)) for k in acked]
    for x in th:
        x.start()
    time.sleep(2)
    t0 = time.time()
    shape("m1", ["m2", "m3"], loss=True)
    shape("m2", ["m1"], loss=True)
    shape("m3", ["m1"], loss=True)
    print("partition at t = 0 s")
    new_primary, m1_down, events = None, None, []
    stale_reads = []
    while time.time() - t0 < seconds:
        now = time.time() - t0
        if new_primary is None:
            for n in ("m2", "m3"):
                if hello(n).get("isWritablePrimary"):
                    new_primary = (n, now)
                    client(n).test.b.update_one({"_id": "counter"}, {"$set": {"v": 1}})   # w:majority
                    events.append(f"t = {now:5.1f} s  {n} is primary; counter set to 1 there (w:majority)")
        if m1_down is None and not hello("m1").get("isWritablePrimary"):
            m1_down = now
            events.append(f"t = {now:5.1f} s  m1 stepped down (no longer writable primary)")
        if new_primary and int(now) % 5 == 0 and len(stale_reads) < 4 and \
                (not stale_reads or now - stale_reads[-1][0] > 4):
            c1 = client("m1", read_preference=ReadPreference.SECONDARY_PREFERRED)
            v_old = c1.test.b.find_one({"_id": "counter"})["v"]
            v_new = client(new_primary[0]).test.b.find_one({"_id": "counter"})["v"]
            stale_reads.append((now, v_old, v_new))
        time.sleep(0.1)
    for e in events:
        print(e)
    for now, v_old, v_new in stale_reads:
        print(f"t = {now:5.1f} s  read counter: m1 says {v_old}, {new_primary[0]} says {v_new}")
    acked_before = {k: sum(1 for t, _ in v if t < t0) for k, v in acked.items()}
    acked_during = {k: [i for t, i in v if t >= t0] for k, v in acked.items()}
    for k in acked:
        print(f"{k:<5} acknowledged before the partition {acked_before[k]:>4}, during it {len(acked_during[k]):>4}, "
              f"failed or timed out during it {failed[k]:>4}")
    shape_all(NODES, 0)
    t_heal = time.time()
    print(f"healed at t = {t_heal - t0:.1f} s")
    wait_for(lambda: hello("m1").get("secondary"), timeout=120)
    p = new_primary[0]
    wait_for(lambda: client(p).test.b.count_documents({}) and
             client("m1", read_preference=ReadPreference.SECONDARY_PREFERRED).test.b.count_documents({})
             == client(p).test.b.count_documents({}), timeout=120)
    print(f"m1 rejoined as a secondary and caught up {time.time() - t_heal:.1f} s after healing")
    stop.set()
    for x in th:
        x.join()
    final = {d["_id"] for d in client(p).test.b.with_options(read_concern=ReadConcern("majority")).find({}, {"_id": 1})}
    for k in acked:
        ids = [i for _, i in acked[k]]
        lost = [i for i in ids if i not in final]
        print(f"{k:<5} acknowledged in total {len(ids):>4}; missing after the heal: {len(lost):>4}")
    print("m1 rollback directory:", sh("docker exec m1 bash -c 'ls -R /data/db/rollback 2>/dev/null | head -5'")
          or "(none)")


if __name__ == "__main__":
    print("MongoDB", sh("docker run --rm dist-mongo82 mongod --version | head -1"))
    start_set()
    part_a()
    part_b()
    sh("docker rm -f " + " ".join(NODES))
