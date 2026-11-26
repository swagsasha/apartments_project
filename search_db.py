import sqlite3

def search_apartments(district, max_price):
    conn = sqlite3.connect("apartments.db")
    cursor = conn.cursor()

    query = "SELECT district,rooms, price FROM apartments WHERE district = ? AND  price <= ?"
    cursor.execute(query,(district, max_price))
    found = cursor.fetchall()
    conn.close()
    return found



