"""What counts as a wanted product: lamb and beef JOINTS, and uncooked salmon (whole, a side, or 500 g and over).
Never chicken, duck or turkey. Edit the word lists below to change the rules; run test_filters.py after any change."""
import re

POULTRY = ("chicken", "duck", "turkey", "poultry", "goose", "gammon", "pork", "ham ")
NONMEAT = ("crisps", "gravy", "stock", "seasoning", "yorkshire", "flavour", "noodle", "soup", "sauce", "rub ", "marinade", "dog ", "cat ", "pet ", "treat", "bone broth", "tin", "tinned", "canned")
COMMON_EXCL = ("mince", "diced", "dice ", "burger", "cooked", "slow cooked", "ready to", "ready meal", "pie", "pasty", "casserole", "stew", "stewing", "stir fry", "stir-fry", "kebab", "sausage",
               "meatball", "sliced", "deli", "pulled", "shredded", "carvery", "sandwich", "wrap", "curry", "tikka", "steak", "chop", "chops", "cutlet", "short rib", "spare rib", "ribs ",
               "liver", "kidney", "tongue", "oxtail", "cheek", "koftas", "kofta", "strips", "fajita", "bolognese", "lasagne", "mixed", "selection", "platter", "pack of")
JOINT = {"beef": ("joint", "topside", "silverside", "brisket", "rib of beef", "fore rib", "forerib", "rib joint", "sirloin joint", "rump joint", "top rump", "thick flank", "rolled", "roasting", "roast"),
         "lamb": ("joint", "leg", "shoulder", "rolled", "crown", "saddle", "rack", "boned", "roasting", "roast")}
SALMON_EXCL = ("smoked", "cooked", "hot smoked", "fishcake", "fish cake", "poached", "teriyaki", "marinated", "pie", "pate", "pâté", "sushi", "sashimi", "flakes", "en croute", "coated",
               "breaded", "crumb", "in sauce", "ready", "canned", "tinned", "pouch", "burger", "parcel", "bake", "glazed", "baked", "grilled", "wellington", "roulade", "cured", "gravadlax", "trimmings")

def has_any(t, words):
    """Whole-word match, so 'tin' does not match 'roasting' and 'ham' does not match 'chamber'."""
    return any(re.search(r"(?<![a-z])" + re.escape(w.strip()) + r"(?![a-z])", t) for w in words)

def parse_weight_g(text):
    """Pack weight in grams from a title such as '1.2kg', '500g', '2 x 240g'. None if not found."""
    t = text.lower().replace(",", "")
    m = re.search(r"(\d+)\s*x\s*(\d+(?:\.\d+)?)\s*(kg|g)\b", t)
    if m: return int(m.group(1)) * float(m.group(2)) * (1000 if m.group(3) == "kg" else 1)
    m = re.search(r"(\d+(?:\.\d+)?)\s*(kg|g)\b", t)
    if m: return float(m.group(1)) * (1000 if m.group(2) == "kg" else 1)
    return None

def classify(title):
    """Returns 'beef joint', 'lamb joint', 'salmon' or None."""
    t = " " + re.sub(r"\s+", " ", title.lower()) + " "
    if has_any(t, POULTRY): return None
    if has_any(t, NONMEAT): return None
    w = parse_weight_g(title)
    if "salmon" in t:
        if has_any(t, SALMON_EXCL): return None
        if re.search(r"\bwhole\b|\bside\b|\bsides\b", t) or (w is not None and w >= 500): return "salmon"
        return None
    for meat in ("beef", "lamb"):
        if meat in t:
            if has_any(t, COMMON_EXCL): return None
            if has_any(t, JOINT[meat]): return f"{meat} joint"
    return None
