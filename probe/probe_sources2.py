#!/usr/bin/env python3
"""Probe 2: Lidl UK, Costco UK, Aldi, Morrisons meat pages, Trolley robots/terms. Status only; one plain request each, no evasion, no logins."""
import re, urllib.request, urllib.error, urllib.parse
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def get(u, n=500000):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "en-GB,en;q=0.9"}), timeout=30); return r.status, r.read(n).decode("utf-8", "replace")
    except urllib.error.HTTPError as e: return e.code, e.read(3000).decode("utf-8", "replace")
    except Exception as e: return type(e).__name__, str(e)[:80]
def show(nm, u, pat=None):
    st, b = get(u); t = re.search(r"<title[^>]*>(.*?)</title>", b, re.S | re.I); print(f"{nm}: {st} {len(b)}b title={(t.group(1).strip()[:70] if t else '-')!r} £={b.count('£')} ld+json={'application/ld+json' in b}")
    if pat:
        for m in list(dict.fromkeys(re.findall(pat, b, re.I)))[:8]: print("    ", m[:150])
    return st, b
show("Lidl home", "https://www.lidl.co.uk/")
show("Lidl offers", "https://www.lidl.co.uk/c/offers/s10008107", r'href="([^"]*(?:meat|beef|lamb|salmon|fish)[^"]*)"')
st, b = show("Lidl robots", "https://www.lidl.co.uk/robots.txt"); print("   ", [l for l in b.splitlines()[:25]])
show("Costco UK home", "https://www.costco.co.uk/")
show("Costco UK meat", "https://www.costco.co.uk/Food/Fresh-Chilled/Meat/c/cos_9.1")
st, b = show("Costco robots", "https://www.costco.co.uk/robots.txt"); print("   ", [l for l in b.splitlines()[:12]])
show("Aldi home", "https://www.aldi.co.uk/")
show("Aldi meat", "https://www.aldi.co.uk/products/fresh-food/meat-poultry")
show("Tesco beef joints", "https://www.tesco.com/groceries/en-GB/shop/fresh-food/beef/roasting-joints/all")
show("Sainsburys beef joints", "https://www.sainsburys.co.uk/shop/gb/groceries/meat-fish/beef-joints")
show("Asda beef joints", "https://groceries.asda.com/aisle/meat-poultry-fish/beef")
show("Morrisons beef", "https://groceries.morrisons.com/browse/meat-poultry-179549/beef-179593", r'"name":"([^"]{5,80})"')
show("Morrisons search beef joint", "https://groceries.morrisons.com/search?entry=beef+joint", r'"name":"([^"]{5,80})"')
show("Trolley home", "https://www.trolley.co.uk/", r'href="(/(?:cat|category|groceries|compare)[^"]*)"')
st, b = show("Trolley robots", "https://www.trolley.co.uk/robots.txt"); print("   ", [l for l in b.splitlines()[:25]])
show("Trolley terms", "https://www.trolley.co.uk/terms/")
