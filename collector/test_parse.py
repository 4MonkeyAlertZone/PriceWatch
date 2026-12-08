from pw_collect import parse_item
t = parse_item({"title": "Morrisons Market Street Beef Topside Joint 1.2kg", "text": "Morrisons Market Street Beef Topside Joint 1.2kg Was £9.50 Now £8.00 £6.67/kg Add", "url": "u"})
assert t["price"] == 8.0 and abs(t["per_kg"] - 6.67) < 0.01 and t["category"] == "beef joint", t
t = parse_item({"title": "Scottish Salmon Side 1kg", "text": "Scottish Salmon Side 1kg £14.00 £14.00 per kg", "url": "u"}); assert t["category"] == "salmon" and t["per_kg"] == 14.0, t
t = parse_item({"title": "Lamb Leg Joint 2kg", "text": "Lamb Leg Joint 2kg £16.00", "url": "u"}); assert t["per_kg"] == 8.0 and t["category"] == "lamb joint", t
t = parse_item({"title": "Tesco Finest Salmon Fillets 240g", "text": "Salmon Fillets 240g £4.00 £16.67/kg", "url": "u"}); assert t["category"] is None
t = parse_item({"title": "x", "text": "no price here", "url": "u"}); assert t is None
print("tile parsing: ok")
