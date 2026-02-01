import requests
import selectorlib
from send_email import sendEmail
import time
import sqlite3



# Website URL to scrape tour data from
URL = "https://programmer100.pythonanywhere.com/tours/"

# Headers make the request look like it comes from a real browser
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/39.0.2171.95 Safari/537.36"
    )
}

# Connect to the SQLite database
CONNECTION = sqlite3.connect("data.db")


# Download the HTML content from the website
def scrape(url):
    response = requests.get(url, headers=HEADERS)
    return response.text


# Extract tour information from the HTML source
def extract(source):
    extractor = selectorlib.Extractor.from_yaml_file("extract.yaml")
    return extractor.extract(source)["tours"]


# Save new tour data into the database
def store(extracted):
    row = extracted.split(",")
    row = [item.strip() for item in row]

    cursor = CONNECTION.cursor()
    cursor.execute("INSERT INTO events VALUES (?, ?, ?)", row)
    CONNECTION.commit()


# Check if the tour already exists in the database
def read(extracted):
    row = extracted.split(",")
    row = [item.strip() for item in row]
    band, city, date = row

    cursor = CONNECTION.cursor()
    cursor.execute(
        "SELECT * FROM events WHERE band=? AND city=? AND date=?",
        (band, city, date),
    )

    rows = cursor.fetchall()
    return rows


# Run the scraper continuously
if __name__ == "__main__":
    while True:
        # Get the webpage HTML
        scraped = scrape(URL)

        # Extract tour data
        extracted = extract(scraped)
        print(extracted)

        # Only continue if tours are available
        if extracted != "No upcoming tours":
            # Check if the tour is already stored
            row = read(extracted)

            # If not found, store it and send an email
            if not row:
                store(extracted)
                sendEmail("There is a new tour available! Check it out!")

        # Wait before checking again
        time.sleep(2)
