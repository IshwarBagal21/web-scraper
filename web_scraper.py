import requests
from bs4 import BeautifulSoup
from datetime import datetime

print("\n=== SMART WEB SCRAPER ===\n")

limit = int(input("How many news headlines do you want? "))

url = "https://news.ycombinator.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

titles = soup.find_all("span", class_="titleline")

time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

file = open("news.txt", "w", encoding="utf-8")
file.write("NEWS SCRAPED AT: " + time_now + "\n\n")

print("\n📰 LATEST NEWS:\n")

for i, title in enumerate(titles[:limit]):
    news = f"{i+1}. {title.text}"
    print(news)
    file.write(news + "\n")

file.close()

print("\n✅ News saved to news.txt file")