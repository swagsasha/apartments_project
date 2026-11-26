import json

with open("apartments.json", "r", encoding="UTF-8") as file:
    data = json.load(file)

def search_apartments(district,max_price):
    found = []
    for apt in data:
        if apt['district'] == district and apt['price'] <= max_price:
            found.append(apt)
    return found


