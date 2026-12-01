"""Helpers for the M03 Ch3 §4 experiments: run docker commands, and shape the network between containers with tc netem.

Every container sits on one Docker network, `distnet`. The client (this Python process) talks to each container through
a published port, so its traffic goes through the Docker bridge gateway and is never delayed or dropped: only traffic
*between* database nodes is. That is the situation the section studies: the nodes are in different zones or regions,
the application sits next to one of them.

How the shaping works, inside one container (needs --cap-add NET_ADMIN and iproute2, see Dockerfile.*):

    tc qdisc add dev eth0 root handle 1: prio bands 4          # bands 1-3 carry normal traffic (default priomap)
    tc qdisc add dev eth0 parent 1:4 handle 40: netem delay 35ms   # band 4 delays (or drops) every packet
    tc filter add dev eth0 parent 1: protocol ip prio 1 u32 match ip dst <peer ip>/32 flowid 1:4

Only packets addressed to the listed peers enter band 4. Delay is one-way, so the same setting on both nodes adds
2 x delay to their round-trip time.
"""
import subprocess
import time

NET = "distnet"


def sh(cmd, check=True, quiet=True):
    """Run a shell command; return stdout. Raise on failure when check is set."""
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"{cmd}\n{r.stdout}\n{r.stderr}")
    if not quiet:
        print(r.stdout, end="")
    return r.stdout.strip()


def ensure_network():
    if not sh(f"docker network ls -q -f name=^{NET}$"):
        sh(f"docker network create {NET}")


def ip_of(container):
    return sh(f"docker inspect -f '{{{{(index .NetworkSettings.Networks \"{NET}\").IPAddress}}}}' {container}")


def shape(container, peers, delay_ms=0.0, loss=False):
    """Delay (one-way, ms) or drop all packets from `container` to each container in `peers`. Replaces any earlier
    shaping on `container`. delay_ms=0 and loss=False removes it."""
    sh(f"docker exec {container} tc qdisc del dev eth0 root", check=False)
    if not loss and delay_ms <= 0:
        return
    sh(f"docker exec {container} tc qdisc add dev eth0 root handle 1: prio bands 4")
    rule = "loss 100%" if loss else f"delay {delay_ms}ms"
    sh(f"docker exec {container} tc qdisc add dev eth0 parent 1:4 handle 40: netem {rule}")
    for p in peers:
        sh(f"docker exec {container} tc filter add dev eth0 parent 1: protocol ip prio 1 u32 "
           f"match ip dst {ip_of(p)}/32 flowid 1:4")


def shape_all(nodes, delay_ms=0.0):
    """The same one-way delay between every pair of nodes."""
    for n in nodes:
        shape(n, [m for m in nodes if m != n], delay_ms)


def wait_for(fn, timeout=60.0, every=0.2):
    """Call fn() until it returns a truthy value or raises nothing; return that value."""
    t = time.time()
    last = None
    while time.time() - t < timeout:
        try:
            v = fn()
            if v:
                return v
        except Exception as e:  # noqa: BLE001 - servers are expected to refuse connections while starting
            last = e
        time.sleep(every)
    raise TimeoutError(f"gave up after {timeout}s: {last}")
