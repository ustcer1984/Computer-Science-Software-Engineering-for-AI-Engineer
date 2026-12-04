"""§3: what auto_explain writes to the server log, for the skewed summary query.

The server runs with auto_explain loaded (common.SETTINGS). This session lowers the threshold to 5 ms, then runs the
summary query for 200 ordinary users and 2 power users. Only the slow executions are logged, each with its plan as it
actually ran and the parameter value that made it slow.

Output: autoexplain-out.txt (the new log lines).  Run: python autoexplain.py
"""
import os
import random

import common
from psycopg.types.numeric import Int8

HERE = os.path.dirname(os.path.abspath(__file__))
Q = "SELECT count(*), coalesce(sum(total), 0) FROM orders WHERE user_id = %s"


def main():
    common.start()
    mark = int(common.sh(f"docker logs {common.NAME} 2>&1 | wc -l"))
    rng = random.Random(3)
    users = [rng.randint(21, 100_000) for _ in range(200)] + [3, 17]
    rng.shuffle(users)
    with common.connect() as c:
        c.execute("SET auto_explain.log_min_duration = 5")      # ms; superuser-only setting, per session here
        c.execute("SET log_min_duration_statement = -1")        # keep the slow-query log out of this capture
        for u in users:
            c.execute(Q, (Int8(u),)).fetchall()
    log = common.sh(f"docker logs {common.NAME} 2>&1 | tail -n +{mark + 1}")
    with open(os.path.join(HERE, "autoexplain-out.txt"), "w") as f:
        f.write(f"{len(users)} executions of the summary query; auto_explain.log_min_duration = 5 ms\n\n{log}\n")
    print(log)


if __name__ == "__main__":
    main()
