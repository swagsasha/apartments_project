import sqlite3
conn = sqlite3.connect("apartments.db")
cursor = conn.cursor()

cursor.execute(""" CREATE TABLE IF NOT EXISTS apartments(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            district TEXT,
            rooms INTEGER,
            price INTEGER)""")
cursor.execute("""INSERT INTO apartments(district, rooms, price) 
                                VALUES("Юнусабад", 2, 450)""")

cursor.execute("""INSERT INTO apartments(district, rooms, price)
                                    VALUES("Чиланзар",1, 300)""")

cursor.execute("""INSERT INTO apartments(district, rooms,price)
                                    VALUES("Юнусабад", 3, 700)""")

cursor.execute("""INSERT INTO apartments(district, rooms, price)
                                VALUES("Юнусабад", 2, 550)""")

cursor.execute("""INSERT INTO apartments(district, rooms, price)
                                VALUES("Мирабад", 2, 480)""")


