import sqlite3
import requests

DB = "starwars.db"
API_ROOT = "https://swapi.info/api"


def connect():
    return sqlite3.connect(DB)


def import_films():
    conn = connect()
    cur = conn.cursor()
    data = requests.get(f"{API_ROOT}/films").json()
    for item in data:
        item_id = item["url"].split("/")[-1]
        cur.execute("INSERT OR IGNORE INTO films VALUES (?, ?)", (item_id, item["title"]))
    conn.commit()
    conn.close()


def show_films():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM films")
    print(cur.fetchall())
    conn.close()


def import_people():
    conn = connect()
    cur = conn.cursor()
    data = requests.get(f"{API_ROOT}/people").json()
    for item in data:
        item_id = item["url"].split("/")[-1]
        cur.execute("INSERT OR IGNORE INTO people VALUES (?, ?)", (item_id, item["name"]))
    conn.commit()
    conn.close()


def show_people():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM people")
    print(cur.fetchall())
    conn.close()


def import_planets():
    conn = connect()
    cur = conn.cursor()
    data = requests.get(f"{API_ROOT}/planets").json()
    for item in data:
        item_id = item["url"].split("/")[-1]
        cur.execute("INSERT OR IGNORE INTO planets VALUES (?, ?)", (item_id, item["name"]))
    conn.commit()
    conn.close()


def show_planets():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM planets")
    print(cur.fetchall())
    conn.close()


def import_species():
    conn = connect()
    cur = conn.cursor()
    data = requests.get(f"{API_ROOT}/species").json()
    for item in data:
        item_id = item["url"].split("/")[-1]
        cur.execute("INSERT OR IGNORE INTO species VALUES (?, ?)", (item_id, item["name"]))
    conn.commit()
    conn.close()


def show_species():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM species")
    print(cur.fetchall())
    conn.close()


def import_starships():
    conn = connect()
    cur = conn.cursor()
    data = requests.get(f"{API_ROOT}/starships").json()
    for item in data:
        item_id = item["url"].split("/")[-1]
        cur.execute("INSERT OR IGNORE INTO starships VALUES (?, ?)", (item_id, item["name"]))
    conn.commit()
    conn.close()


def show_starships():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM starships")
    print(cur.fetchall())
    conn.close()


def import_vehicles():
    conn = connect()
    cur = conn.cursor()
    data = requests.get(f"{API_ROOT}/vehicles").json()
    for item in data:
        item_id = item["url"].split("/")[-1]
        cur.execute("INSERT OR IGNORE INTO vehicles VALUES (?, ?)", (item_id, item["name"]))
    conn.commit()
    conn.close()


def show_vehicles():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM vehicles")
    print(cur.fetchall())
    conn.close()
