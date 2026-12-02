
import requests
from bs4 import BeautifulSoup
import json


def scrape_website():

    url = "https://books.toscrape.com/"

    print("===== WEB SCRAPER PROJECT =====")

    try:
        # Send request to website
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response.raise_for_status()

        # Read HTML content
        soup = BeautifulSoup(response.text, "html.parser")

        # Extract book titles
        books = soup.find_all("h3")

        data = []

        for book in books:
            title = book.find("a").get("title")

            if title:
                data.append({
                    "title": title.strip()
                })

        # Display extracted data
        print("\nExtracted Book Titles:\n")

        for item in data:
            print(item["title"])

        # Save data in text file
        with open("headlines.txt", "w", encoding="utf-8") as file:
            for item in data:
                file.write(item["title"] + "\n")

        # Save data in JSON file
        with open("headlines.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print("\nTotal Books Extracted:", len(data))
        print("Data saved successfully!")

    except requests.exceptions.RequestException as error:
        print("Website request failed:", error)

    except Exception as error:
        print("Something went wrong:", error)


scrape_website()
