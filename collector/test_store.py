import os, tempfile
from pw_store import db, save, drop_check
p = os.path.join(tempfile.mkdtemp(), "t.db"); c = db(p)
for d in range(1, 11): save(c, f"2026-12-{d:02d}", "Morrisons", "beef joint", "Beef Topside 1kg", 10.0, 10.0, "u")
save(c, "2026-12-11", "Morrisons", "beef joint", "Beef Topside 1kg", 8.0, 8.0, "u")      # 20% below the median
save(c, "2026-12-12", "Morrisons", "beef joint", "Beef Topside 1kg", 9.0, 9.0, "u")      # 10% below: no alert
a = drop_check(c, "2026-12-11", "Morrisons", "Beef Topside 1kg"); b = drop_check(c, "2026-12-12", "Morrisons", "Beef Topside 1kg")
assert a and abs(a["pct"] - 20) < 0.01 and a["days"] == 10, a
assert b is None, b
save(c, "2026-12-03", "Aldi", "salmon", "New Salmon Side", 5, 10, "u"); assert drop_check(c, "2026-12-03", "Aldi", "New Salmon Side") is None   # too little history
print("store and drop rule: ok")
