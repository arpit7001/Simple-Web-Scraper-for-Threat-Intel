import requests
from bs4 import BeautifulSoup

url = input("Enter authorized webpage URL: ")

headers = {
    "User-Agent": "SecurityResearchBot/1.0"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print("\nThreat Intelligence Headlines:\n")

    headlines = soup.find_all(["h1", "h2", "h3"])

    for i, headline in enumerate(headlines, 1):
        text = headline.get_text(" ", strip=True)

        if text:
            print(f"{i}. {text}")

except requests.RequestException as e:
    print("Error:", e)