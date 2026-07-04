import os
import requests
import webbrowser
from bs4 import BeautifulSoup
from urllib.parse import quote, unquote, parse_qs, urlparse
from google_play_scraper import search, app

print("=" * 40)
print("        APP SEARCH TOOL")
print("=" * 40)

app_name = input("Enter App Name: ")
try:
    play = search(app_name, n_hits=1)

    if play:
        play = play[0]

        print("\nPlay Store Info")
        print("Developer:", play["developer"])
        print("Rating:", play["score"])
        print("Installs:", play["installs"])
        print("Version:", play.get("version", "N/A"))
        print("Updated:", play.get("updated", "N/A"))
        print("Genre:", play.get("genre", "N/A"))
        print("Free:", play.get("free", "N/A"))
        
except Exception as e:
    print (e)
query = quote(app_name)
url = f"https://html.duckduckgo.com/html/?q={query}"

headers = {
    "User-Agent": "Mozilla/5.0"
}

selected_links = []

try:
    response = requests.get(url, headers=headers)

    print("\nStatus Code:", response.status_code)
    print("Search URL:", url)

    soup = BeautifulSoup(response.text, "html.parser")

    print("\nPage Title:")
    print(soup.title.text)

    results = soup.select(".result__title")

    print("\nTop Results:")

    for i, result in enumerate(results[:5], 1):
        print(f"\n{i}. {result.get_text(strip=True)}")

        link = result.find("a")
        if link:
            href = link.get("href")

            if "uddg=" in href:
                real_url = parse_qs(urlparse(href).query).get("uddg", [""])[0]
                real_url = unquote(real_url)
            selected_links.append(real_url)

    choice = int(input("\nSelect Result (1-5): "))

    if 1 <= choice <= len(selected_links):
        print("\nOpening:", selected_links[choice - 1])
        os.system(f'termux-open "{selected_links[choice - 1]}"')

except Exception as e:
    print("Error:", e)
