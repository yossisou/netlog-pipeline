from netlog.generate import generate
from netlog.pipeline import load
from netlog.report import report

generate("data/router.log")
loaded, rejected = load("data/router.log", "data/netlog.db")
print(f"Loaded {loaded} events, rejected {rejected} malformed line(s)")

for title, rows in report("data/netlog.db").items():
    print(f"\n{title}")
    for router, count in rows:
        print(f"  {router}: {count}")
