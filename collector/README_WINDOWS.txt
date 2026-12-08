PRICEWATCH ON WINDOWS  (reads public web pages once a day, sends Telegram alerts, places no orders, never logs in)

What it does: once a day it opens each store's search pages for "beef joint", "lamb joint" and "salmon side" in a real browser window, keeps only
the products you want (lamb and beef JOINTS, uncooked salmon whole / side / 500 g or more; never chicken, duck or turkey, mince, diced,
burgers, cooked or deli), saves the prices, and messages you on Telegram when a price is 15% below its 30-day median (needs 5 days of history),
or below a per-kg target you set. It checks each site's robots.txt first and skips pages that disallow it. If a store shows an access-denied or
bot-check page it STOPS for that store, tells you once a week, and does not retry or try to get round it.

Stores switched on: Tesco, Sainsbury's, Asda, Morrisons, Aldi. Off: Lidl (no online shop) and Costco (prices are members-only behind a login).
Read each store's terms of use yourself; some forbid automated access. Use this for personal price watching only, at this low volume.

ONE-TIME SETUP
1. Install Python 3.10 or newer from https://www.python.org/downloads/ . TICK "Add python.exe to PATH" on the first screen.
2. Unzip this folder somewhere permanent, e.g. C:\PriceWatch (not Downloads).
3. Open PowerShell in the folder (File Explorer > click the address bar, type powershell, Enter) and run, one at a time:
      py -m pip install playwright
      py -m playwright install chromium
   (If you have Google Chrome installed it is used automatically; the second command is only the fallback.)
4. Copy config.example.txt to config.txt. Put your bot token after TELEGRAM_BOT_TOKEN=   (from BotFather; never share it). TELEGRAM_CHAT_ID is already filled in.
5. Test the logic (no internet needed): in PowerShell run   py test_filters.py ; py test_parse.py ; py test_store.py   -- each should print "ok".
6. First real run, one store: double-click run_pricewatch.bat after editing nothing, or from PowerShell:   .\run_pricewatch.bat Morrisons
   A browser window will open and close by itself for about a minute per store. Do not click in it. Then open pricewatch_run.log and latest_prices.csv.
   You should also get a "first run done" Telegram message.
7. If a store shows 0 tiles or "blocked", send me the last lines of pricewatch_run.log and the files in the snapshots folder (a .png and .html per page).
   That tells me what each site's page looks like so I can adjust the reading step. Expect to need one or two rounds of that: I could not test
   against the live sites from my side (they block my servers), so the page-reading step is a first version.
8. When it works, right-click install_task.ps1 > Run with PowerShell. It runs daily at 09:30 (and as soon as possible if the PC was off).

DAILY LIFE
- latest_prices.csv lists today's wanted products sorted by price per kg. pricewatch.db keeps the history. Back the folder up now and then.
- Change what counts as wanted by editing the word lists in pw_filters.py, then run   py test_filters.py   to check nothing broke.
- Change which stores or searches run in stores.json ("enabled": true/false, and the "queries" list).
- To stop it: Unregister-ScheduledTask -TaskName PriceWatch -Confirm:$false
