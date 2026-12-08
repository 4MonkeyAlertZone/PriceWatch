#!/usr/bin/env python3
"""Probe 3: what a Morrisons search page contains (products, prices, structure). One plain request per query, public pages, no login."""
import re, json, urllib.request, urllib.parse
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "en-GB,en;q=0.9"}), timeout=30).read().decode("utf-8", "replace")
for q in ("beef joint", "lamb leg", "salmon side"):
    b = get("https://groceries.morrisons.com/search?entry=" + urllib.parse.quote_plus(q)); print(f"=== {q}: {len(b)} bytes")
    lds = re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', b, re.S); print(" ld+json blocks:", len(lds), [x[:90].replace("\n", " ") for x in lds[:3]])
    print(" has __PRELOADED_STATE__/__INITIAL_STATE__/window.:", [k for k in ("__PRELOADED_STATE__", "__INITIAL_STATE__", "__NEXT_DATA__", "window.__") if k in b])
    names = re.findall(r'"name":"([^"]{6,90})"', b); print(" names (first 15):", list(dict.fromkeys(names))[:15])
    prices = re.findall(r'£\s?\d+(?:\.\d{2})?', b); print(" £ tokens:", len(prices), prices[:12])
    for m in re.finditer(r'(?i)(beef|lamb|salmon)[^<"]{0,60}', b):
        print("  sample:", m.group(0)[:100]); break
    items = re.findall(r'data-test="fop-title"[^>]*>(.*?)<', b)[:5]; print(" fop-title:", items)
    i = b.find("£"); print(" context around first £:", re.sub(r"\s+", " ", b[max(0, i - 300):i + 120]))
