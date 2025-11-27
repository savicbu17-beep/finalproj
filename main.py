import requests
from bs4 import BeautifulSoup
import sqlite3

conn = sqlite3.connect("events.db")
c = conn.cursor()
c.execute("CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY, name TEXT, date TEXT, place TEXT)")

soup = BeautifulSoup(requests.get("https://moemisto.ua/km").text, "html.parser")

for ev in soup.select("article"):  # перевірити селектор
    n = ev.find("h3")
    if not n: continue
    name = n.text.strip()
    date = ev.select_one(".date").text.strip() if ev.select_one(".date") else "Н/Д"
    place = ev.select_one(".place").text.strip() if ev.select_one(".place") else "Н/Д"
    c.execute("INSERT INTO events (name, date, place) VALUES (?, ?, ?)", (name, date, place))

conn.commit()

for row in c.execute("SELECT * FROM events LIMIT 5"): print(row)
conn.close()