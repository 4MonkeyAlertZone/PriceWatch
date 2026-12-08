"""Price history (SQLite) and the drop rule."""
import sqlite3, statistics, datetime as dt

def db(path="pricewatch.db"):
    c = sqlite3.connect(path)
    c.execute("create table if not exists obs (day text, store text, category text, title text, price real, per_kg real, url text, primary key (day, store, title))")
    return c

def save(c, day, store, category, title, price, per_kg, url):
    c.execute("insert or replace into obs values (?,?,?,?,?,?,?)", (day, store, category, title, price, per_kg, url)); c.commit()

def drop_check(c, day, store, title, value_col="per_kg", drop=0.15, min_days=5, window=30):
    """Alert info if today's value is at least `drop` below the median of the previous `window` days (needs >= min_days earlier days). None otherwise."""
    cur = c.execute(f"select {value_col} from obs where day=? and store=? and title=?", (day, store, title)).fetchone()
    if not cur or cur[0] is None: return None
    start = (dt.date.fromisoformat(day) - dt.timedelta(days=window)).isoformat()
    rows = [r[0] for r in c.execute(f"select {value_col} from obs where store=? and title=? and day<? and day>=? and {value_col} is not null", (store, title, day, start))]
    if len(rows) < min_days: return None
    med = statistics.median(rows)
    if med > 0 and cur[0] <= med * (1 - drop): return {"now": cur[0], "median": med, "pct": (1 - cur[0] / med) * 100, "days": len(rows)}
    return None
