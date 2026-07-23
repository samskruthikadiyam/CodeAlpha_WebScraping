import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send request to website
response = requests.get(url)

# Check if website opened successfully
if response.status_code == 200:
    print("Website accessed successfully!")

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # List to store scraped data
    books_data = []

    # Find all book containers
    books = soup.find_all("article", class_="product_pod")

    # Extract data from each book
    for book in books:
        # Book title
        title = book.h3.a["title"]

        # Book price
        price = book.find("p", class_="price_color").text

        # Book availability
        availability = book.find(
            "p",
            class_="instock availability"
        ).text.strip()

        # Add data to list
        books_data.append({
            "Title": title,
            "Price": price,
            "Availability": availability
        })

    # Convert data into DataFrame
    df = pd.DataFrame(books_data)

    # Display scraped data
    print("\nScraped Book Data:")
    print(df)

    # Save data to CSV
    df.to_csv("scraped_books.csv", index=False)

    print("\nData saved successfully!")
    print("File created: scraped_books.csv")

else:
    print("Failed to access the website.")
    print("Status Code:", response.status_code)