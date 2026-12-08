#!/usr/bin/env python3
"""Probe: which UK supermarket / open price sources answer from a GitHub Actions runner. Status only; reads public pages once each, no logins."""
import re, urllib.request, urllib.error, urllib.parse
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def get(u, accept="text/html,application/json"):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA, "Accept": accept, "Accept-Language": "en-GB,en;q=0.9"}), timeout=30)
        return r.status, r.headers.get("content-type", ""), r.read(400000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e: return e.code, e.headers.get("content-type", "") if e.headers else "", e.read(2000).decode("utf-8", "replace")
    except Exception as e: return type(e).__name__, "", str(e)[:80]
SITES = {
 "Tesco search": "https://www.tesco.com/groceries/en-GB/search?query=milk",
 "Sainsburys search": "https://www.sainsburys.co.uk/gol-ui/SearchResults/milk",
 "Sainsburys API": "https://www.sainsburys.co.uk/groceries-api/gol-services/product/v1/product?filter%5Bkeyword%5D=milk&page_number=1&page_size=3",
 "Asda search": "https://groceries.asda.com/search/milk",
 "Morrisons search": "https://groceries.morrisons.com/search?entry=milk",
 "Aldi site": "https://www.aldi.co.uk/products/fresh-food/milk-dairy",
 "Waitrose search": "https://www.waitrose.com/ecom/shop/search?searchTerm=milk",
 "Ocado search": "https://www.ocado.com/search?entry=milk",
 "Iceland search": "https://www.iceland.co.uk/search?q=milk",
 "Co-op search": "https://shop.coop.co.uk/search/milk",
 "Open Prices API": "https://prices.openfoodfacts.org/api/v1/prices?page_size=2",
 "Open Food Facts product": "https://world.openfoodfacts.org/api/v2/product/5000169123453.json",
 "Trolley search": "https://www.trolley.co.uk/search/?from=search&q=milk",
}
MARK = re.compile(r"(access denied|captcha|cloudflare|akamai|perimeterx|px-captcha|incapsula|request blocked|are you a robot|unusual traffic|_abck|datadome)", re.I)
for nm, u in SITES.items():
    st, ct, body = get(u); host = urllib.parse.urlparse(u).netloc
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    flags = sorted(set(m.lower() for m in MARK.findall(body[:60000])))
    feats = [k for k, p in (("__NEXT_DATA__", "__NEXT_DATA__"), ("JSON-LD", "application/ld+json"), ("price", "£")) if p in body]
    print(f"{nm}: {st} {ct[:30]} {len(body)}b title={(t.group(1).strip()[:60] if t else '-')!r} blockmarks={flags} features={feats}")
    rs, _, rb = get(f"https://{host}/robots.txt")
    dis = [l.strip() for l in rb.splitlines() if l.lower().startswith(("disallow", "user-agent")) and rs == 200][:0]
    rel = [l.strip() for l in rb.splitlines() if rs == 200 and l.lower().startswith("disallow") and any(k in l.lower() for k in ("search", "product", "groceries", "api"))][:4]
    print(f"   robots.txt {rs}; relevant disallows: {rel}")
