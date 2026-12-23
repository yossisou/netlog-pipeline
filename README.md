# netlog-pipeline

A small ETL pipeline: Cisco-style router logs → parsed records → SQLite → SQL report.

**The data is simulated** by `netlog/generate.py`; it does not come from a real network.

## Run
Python 3.8+, no external packages.

```bash
python main.py
python -m unittest
```

## How it works
1. **Extract:** read the log file line by line.
2. **Transform:** parse each line with a regular expression and reject malformed ones.
3. **Load:** rebuild an `events` table in SQLite, so reruns never duplicate rows.
4. **Report:** answer questions with SQL `GROUP BY` queries.

## Sample output
```
Loaded 2000 events, rejected 1 malformed line(s)

Events per router
  R1: 665
  R2: 639
  R3: 696

Failed logins per router
  R1: 147
  R2: 161
  R3: 176

Interfaces going down, per router
  R1: 85
  R2: 82
  R3: 84
```

## Possible improvements
- Load new lines incrementally
- Alert on repeated failed logins
