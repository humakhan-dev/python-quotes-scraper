import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="text")

print("\nQuotes from Website:\n")

with open("quotes.txt", "w", encoding="utf-8") as file:
    for quote in quotes:
        text = quote.get_text()
        print("-", text)
        file.write(text + "\n")
