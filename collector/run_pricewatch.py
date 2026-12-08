#!/usr/bin/env python3
"""PriceWatch daily run: visit each enabled store's search pages, keep wanted products, store prices, alert on drops via Telegram."""
import os, sys, json, csv, datetime as dt, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pw_collect import collect
from pw_store import db, save, drop_check
HERE = os.path.dirname(os.path.abspath(__file__)); UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

def cfg():
    c = {}
    p = os.path.join(HERE, "config.txt")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line: k, v = line.split("=", 1); c[k.strip()] = v.strip()
    return c

def tg(c, text):
    tok, chat = c.get("TELEGRAM_BOT_TOKEN", ""), c.get("TELEGRAM_CHAT_ID", "")
    if not tok or not chat: print("(no Telegram configured) " + text); return
    try: urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage", data=urllib.parse.urlencode({"chat_id": chat, "text": text, "disable_web_page_preview": "true"}).encode()), timeout=20)
    except Exception as e: print("Telegram send failed:", type(e).__name__)

def main():
    c = cfg(); S = json.load(open(os.path.join(HERE, "stores.json"), encoding="utf-8")); today = dt.date.today().isoformat(); conn = db(os.path.join(HERE, "pricewatch.db"))
    drop = float(c.get("DROP_PERCENT", "15")) / 100; headless = c.get("HEADLESS", "0") == "1"
    sp = os.path.join(HERE, "state.json"); state = json.load(open(sp)) if os.path.exists(sp) else {"first_run_done": False, "blocked_alerted": {}}
    only = sys.argv[1:]; summary = []; alerts = []; rows = []
    for store, s in S["stores"].items():
        if not s.get("enabled") or (only and store not in only): continue
        got = 0; status_all = []
        for q in S["queries"]:
            url = s["search"].replace("{q}", urllib.parse.quote(q))
            status, items = collect(url, UA, os.path.join(HERE, "snapshots"), f"{store}_{q.replace(' ', '_')}_{today}", headless); status_all.append(status)
            print(f"{store} / {q}: {status}, {len(items)} tiles, {sum(1 for i in items if i['category'])} wanted")
            if status == "blocked": break
            for it in items:
                if not it["category"]: continue
                save(conn, today, store, it["category"], it["title"], it["price"], it["per_kg"], it["url"]); got += 1; rows.append((store, it))
                d = drop_check(conn, today, store, it["title"], "per_kg" if it["per_kg"] else "price", drop)
                if d: alerts.append(f"PRICE DROP {store}: {it['title']}\n£{it['price']:.2f}" + (f" (£{it['per_kg']:.2f}/kg)" if it["per_kg"] else "") + f"\n{d['pct']:.0f}% below its {d['days']}-day median (£{d['median']:.2f})\n{it['url']}")
                tgt = c.get("TARGET_PER_KG_" + it["category"].upper().replace(" ", "_"))
                if tgt and it["per_kg"] and it["per_kg"] <= float(tgt): alerts.append(f"BELOW YOUR TARGET {store}: {it['title']}\n£{it['per_kg']:.2f}/kg (target £{float(tgt):.2f}/kg)\n{it['url']}")
        summary.append(f"{store}: " + ("blocked" if "blocked" in status_all else "skipped by robots.txt" if status_all and all(x == "robots" for x in status_all) else f"{got} wanted products"))
        if "blocked" in status_all and dt.date.fromisoformat(state["blocked_alerted"].get(store, "2000-01-01")) < dt.date.today() - dt.timedelta(days=7):
            tg(c, f"PriceWatch: {store} blocked the page today (access denied / bot check). Not retrying. See the snapshots folder."); state["blocked_alerted"][store] = today
    seen = set()
    for a in alerts:
        if a not in seen: seen.add(a); tg(c, a)
    with open(os.path.join(HERE, "latest_prices.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["day", "store", "category", "title", "price", "per_kg", "url"])
        for store, it in sorted(rows, key=lambda r: (r[1]["category"], r[1]["per_kg"] or 1e9)): w.writerow([today, store, it["category"], it["title"], it["price"], it["per_kg"], it["url"]])
    if not state["first_run_done"]:
        tg(c, "PriceWatch first run done.\n" + "\n".join(summary) + "\nNo drop alerts until 5 days of history exist for a product."); state["first_run_done"] = True
    json.dump(state, open(sp, "w"))
    print("\n".join(summary))

if __name__ == "__main__": main()
