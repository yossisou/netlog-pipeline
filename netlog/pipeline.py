"""Extract, transform and load router logs into SQLite."""
import re
import sqlite3

LINE = re.compile(r"^(\S+) (\S+) %(\w+)-(\d)-(\w+): (.+)$")


def parse(line):
    """Return a tuple of fields, or None if the line is malformed."""
    match = LINE.match(line.strip())
    if not match:
        return None
    time, router, facility, severity, code, message = match.groups()
    return time, router, facility, int(severity), code, message


def load(log_path, db_path):
    """Rebuild the events table. Return (loaded, rejected)."""
    with open(log_path) as f:
        parsed = [parse(line) for line in f]
    rows = [row for row in parsed if row]
    con = sqlite3.connect(db_path)
    with con:
        con.execute("DROP TABLE IF EXISTS events")
        con.execute("CREATE TABLE events (time TEXT, router TEXT, facility TEXT, "
                    "severity INTEGER, code TEXT, message TEXT)")
        con.executemany("INSERT INTO events VALUES (?,?,?,?,?,?)", rows)
    con.close()
    return len(rows), len(parsed) - len(rows)
