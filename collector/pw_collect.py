"""Load a store page in a real browser window the way you would, read the product tiles. Polite and rule-following:
- checks the site's robots.txt and skips a page it disallows;
- one page at a time, 8-15 seconds apart, once a day;
- if a page shows an access-denied / bot-check screen it STOPS for that store and reports it (no retries, no workarounds);
- never logs in, never clicks anything."""
import re, time, random, urllib.request, urllib.parse, urllib.robotparser, os
from pw_filters import classify, parse_weight_g

BLOCK_MARKS = ("access denied", "just a moment", "captcha", "unusual traffic", "are you a robot", "request blocked", "perimeterx", "incapsula", "datadome", "verify you are human", "attention required", "pardon our interruption")
JS = """() => {
 const out = []; const seen = new Set();
 for (const a of document.querySelectorAll('a[href]')) {
   let el = a, box = null;
   for (let i = 0; i < 6 && el; i++) { el = el.parentElement; if (el && /£/.test(el.innerText || '') && (el.innerText || '').length < 700) { box = el; break; } }
   if (!box || seen.has(box)) continue; seen.add(box);
   const h = box.querySelector('h1,h2,h3,h4,[data-test*="title" i],[class*="title" i],[class*="name" i]');
   const title = ((h && h.innerText) || a.getAttribute('aria-label') || a.innerText || '').trim().replace(/\\s+/g, ' ');
   out.push({title: title, text: (box.innerText || '').replace(/\\s+/g, ' ').trim(), url: a.href});
 }
 return out; }"""
UNIT = re.compile(r"£\s?(\d+(?:\.\d{1,2})?)\s*(?:/|per)\s*(kg|100\s?g|g)\b", re.I)
MONEY = re.compile(r"£\s?(\d+(?:\.\d{1,2})?)")

def robots_ok(url, ua):
    p = urllib.parse.urlparse(url); rp = urllib.robotparser.RobotFileParser()
    try:
        raw = urllib.request.urlopen(urllib.request.Request(f"{p.scheme}://{p.netloc}/robots.txt", headers={"User-Agent": ua}), timeout=20).read().decode("utf-8", "replace")
    except Exception:
        return True    # no readable robots.txt: nothing to obey (a block page will be caught on the page itself)
    rp.parse(raw.splitlines()); return rp.can_fetch("*", url)

def parse_item(item):
    text = item["text"]; title = item["title"] if len(item["title"]) >= 8 else text[:120]
    unit = UNIT.search(text); per_kg = None
    if unit:
        v = float(unit.group(1)); u = unit.group(2).lower().replace(" ", ""); per_kg = v if u == "kg" else v * 10 if u == "100g" else v * 1000
    rest = UNIT.sub("", text); prices = [float(x) for x in MONEY.findall(rest)]
    if not prices: return None
    price = min(prices); w = parse_weight_g(title)
    if per_kg is None and w: per_kg = price / (w / 1000)
    return {"title": title, "price": price, "per_kg": per_kg, "url": item["url"], "category": classify(title)}

def collect(page_url, ua, snap_dir, tag, headless, delay=True):
    """Returns (status, items): status 'ok', 'blocked', 'robots' or 'error:<msg>'."""
    from playwright.sync_api import sync_playwright
    if not robots_ok(page_url, ua): return "robots", []
    os.makedirs(snap_dir, exist_ok=True)
    with sync_playwright() as p:
        try: browser = p.chromium.launch(channel="chrome", headless=headless)
        except Exception: browser = p.chromium.launch(headless=headless)
        ctx = browser.new_context(locale="en-GB", timezone_id="Europe/London", viewport={"width": 1366, "height": 900}); page = ctx.new_page()
        try:
            resp = page.goto(page_url, wait_until="domcontentloaded", timeout=45000); page.wait_for_timeout(6000)
            for _ in range(3): page.mouse.wheel(0, 1600); page.wait_for_timeout(1200)
            status = resp.status if resp else 0; head = (page.title() + " " + (page.inner_text("body")[:3000] if page.query_selector("body") else "")).lower()
            blocked = status in (403, 429, 503) or any(m in head for m in BLOCK_MARKS)
            raw = page.evaluate(JS) if not blocked else []; items = [x for x in (parse_item(i) for i in raw) if x]
            if blocked or not items:
                page.screenshot(path=os.path.join(snap_dir, f"{tag}.png")); open(os.path.join(snap_dir, f"{tag}.html"), "w", encoding="utf-8").write(page.content())
            return ("blocked" if blocked else "ok"), items
        except Exception as e:
            return f"error:{type(e).__name__}", []
        finally:
            browser.close()
            if delay: time.sleep(random.uniform(8, 15))
