"""Answer a few questions about the loaded events with SQL."""
import sqlite3

QUERIES = {
    "Events per router":
        "SELECT router, COUNT(*) FROM events GROUP BY router ORDER BY router",
    "Failed logins per router":
        "SELECT router, COUNT(*) FROM events WHERE code = 'LOGIN_FAILED' "
        "GROUP BY router ORDER BY router",
    "Interfaces going down, per router":
        "SELECT router, COUNT(*) FROM events WHERE code = 'UPDOWN' "
        "AND message LIKE '%to down' GROUP BY router ORDER BY router",
}


def report(db_path):
    con = sqlite3.connect(db_path)
    results = {title: con.execute(sql).fetchall() for title, sql in QUERIES.items()}
    con.close()
    return results
