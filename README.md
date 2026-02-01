# Tour Scraper + Email Alert (SQLite)

This project scrapes a tours webpage, extracts the latest tour info (band, city, date), saves it into a SQLite database, and sends an email when a new tour appears.

## What it does
- Requests the webpage HTML
- Extracts tour data using `selectorlib` and an `extract.yaml` file
- Checks if the tour already exists in the SQLite database
- If it’s new, it saves it and sends an email alert
- Repeats every 2 seconds

## Files
- `main.py` (or your main script): runs the scraper loop
- `extract.yaml`: tells selectorlib how to find the tour info in the HTML
- `send_email.py`: sends the email notification
- `data.db`: SQLite database (optional to upload)

## Setup
1. Create and activate a virtual environment
2. Install dependencies:
   ```bash
   pip install requests selectorlib
