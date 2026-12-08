#!/usr/bin/env python3
"""Probe 4: Morrisons category (browse) pages for meat and fish: do they server-render product lists with prices? Public pages, one request each, no login."""
import re, urllib.request
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "en-GB,en;q=0.9"}), timeout=30).read().decode("utf-8", "replace")
    except Exception as e: return f"ERR {e}"
home = get("https://groceries.morrisons.com/search?entry=beef"); links = list(dict.fromkeys(re.findall(r'href="(/browse/[^"#?]+)"', home)))
print("browse links on page:", len(links)); sel = [l for l in links if re.search(r"meat|beef|lamb|fish|salmon|roast|joint", l, re.I)]; print("meat/fish links:", sel[:40])
for l in sel[:6]:
    b = get("https://groceries.morrisons.com" + l); titles = re.findall(r'data-test="fop-title"[^>]*>(.*?)<', b)
    print(f"--- {l}: {len(b)}b fop-titles={len(titles)} first={titles[:6]}")
    pr = re.findall(r'data-test="fop-price"[^>]*>(.*?)</span>', b)[:6]; print("   prices:", pr)
    unit = re.findall(r'data-test="fop-price-per-unit"[^>]*>(.*?)<', b)[:4]; print("   per-unit:", unit)
