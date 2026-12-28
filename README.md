# Cricket Auction

Player auction software for a cricket league. The Super Admin, or the Admin of an auction, enters every bid on behalf of the teams. Teams have no login and cannot bid by themselves.

## Start

1. Extract the whole ZIP to a normal folder, for example `D:\CricketAuction`.
2. Install Python 3.10 or newer from https://www.python.org/downloads/ if you do not have it.
3. Double-click `INSTALL_PACKAGES.bat` once. It installs Pillow, needed for JPG photos.
4. Open `main.py` in Python IDLE and press F5, or double-click `START_CRICKET_AUCTION.bat`.

`main.py` is the main entry point. At the first start you create the Super Admin. A sample auction with 8 teams and 48 invented players is ready to practise with.

## Users

| Type | Access |
|---|---|
| Super Admin | Everything: all auctions, users, settings, backups |
| Admin | Only the auctions given to him, with full control of them |
| Client | Only looks at the auctions given to him; cannot bid, change or export |
| Audience | No login: choose an auction and watch |

Everyone can change his own password with My password. The app works on one computer; it can be opened twice for bidding and audience display.

## Running an auction

- Create an auction with purse, base price, squad size, bid increments and timer
- Add teams and players, including photos
- Import teams or players from Excel or CSV
- Create and use power cards
- Configure player categories and compulsory conditions
- Start bidding and use the big-screen audience view
- Export team squads and player details to Excel, PDF or CSV

## Good to know

- Data is stored in `data/cricket.db`, uploads, backups, exports and logs.
- The app makes one backup on the first start of each day and keeps the latest ten.
- PDF files print English letters only.
- Automatic checks: `python -m unittest discover tests`
