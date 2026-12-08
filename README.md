# PriceWatch

UK supermarket price-drop alerts to Telegram. Separate from Scanner (crypto alerts) and Lab (research).

Status: feasibility. First question: which supermarket sources can be read automatically and legally from a scheduled GitHub Actions job. Nothing here places orders or logs in to any account.

Planned shape (to be confirmed once the probe is read): a watchlist of products, a daily snapshot of prices, a drop rule (percent off the usual price, a loyalty or multibuy deal, or below your target), and a Telegram bot that sends the alert.

## Scope (owner, 2026-12-08)
Stores: Tesco, Sainsbury's, Asda, Morrisons, Aldi, Lidl, Costco (if possible).
Products, meat and fish only:
- Lamb and beef JOINTS only. No diced, minced, burgers, cooked products or deli meat.
- Salmon only: uncooked, whole or side, or any pack of 500 g or more.
- No chicken, duck or turkey for now.
Alerts: Telegram.
