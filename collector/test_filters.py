from pw_filters import classify, parse_weight_g
CASES = [
 ("Morrisons Market Street Beef Topside Joint 1.2kg", "beef joint"), ("Tesco British Beef Rolled Brisket Joint 1.5kg", "beef joint"), ("Beef Silverside Roasting Joint 1kg", "beef joint"),
 ("British Beef Mince 500g", None), ("Beef Diced 400g", None), ("Beef Burgers 4 Pack", None), ("Slow Cooked Beef Brisket 500g", None), ("Sliced Roast Beef Deli 100g", None), ("Beef Rump Steak 227g", None), ("Beef Stock Cubes", None),
 ("Lamb Leg Joint 2kg", "lamb joint"), ("British Lamb Half Shoulder 900g", "lamb joint"), ("Lamb Rolled Shoulder Joint 1.1kg", "lamb joint"), ("Lamb Chops 4 Pack", None), ("Diced Lamb 400g", None), ("Lamb Mince 500g", None),
 ("Scottish Salmon Side 1kg", "salmon"), ("Whole Scottish Salmon", "salmon"), ("Salmon Fillets 4 x 130g", "salmon"), ("Salmon Fillets 2 Pack 240g", None), ("Smoked Salmon 200g", None), ("Salmon Fishcakes 300g", None), ("Salmon Fillets 1kg", "salmon"),
 ("Chicken Breast Fillets 1kg", None), ("Turkey Crown 2kg", None), ("Roast Duck Legs", None), ("Pork Loin Joint 1kg", None),
]
bad = 0
for t, want in CASES:
    got = classify(t)
    if got != want: bad += 1; print("FAIL", t, "->", got, "expected", want)
assert parse_weight_g("2 x 240g") == 480 and parse_weight_g("1.2kg") == 1200 and parse_weight_g("no weight") is None
print("filters:", len(CASES) - bad, "of", len(CASES), "ok")
raise SystemExit(1 if bad else 0)
