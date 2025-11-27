import pandas as pd
import random

# Areas in Hyderabad with approximate Lat/Long
areas = {
    "Gachibowli": [17.4401, 78.3489],
    "Hitech City": [17.4435, 78.3772],
    "Jubilee Hills": [17.4311, 78.4112],
    "Banjara Hills": [17.4123, 78.4299],
    "Madhapur": [17.4483, 78.3915],
    "Kondapur": [17.4622, 78.3568],
    "Begumpet": [17.4447, 78.4616]
}

cuisines = ["Biryani", "North Indian", "Chinese", "Continental", "South Indian", "Fast Food", "Bakery"]
names_prefix = ["Royal", "Grand", "Spicy", "Tasty", "Urban", "Desi", "The", "Kitchen", "Chef's", "Hyderabadi"]
names_suffix = ["Grill", "Bistro", "House", "Pot", "Bawarchi", "Point", "Dhaba", "Palace", "Oven", "Bowl"]

data = []

for i in range(150):
    area_name, coords = random.choice(list(areas.items()))
    
    # Add slight random variation to lat/long so they don't stack on top of each other
    lat = coords[0] + random.uniform(-0.01, 0.01)
    lon = coords[1] + random.uniform(-0.01, 0.01)
    
    # Logic: Expensive places usually have better ratings (trend)
    cost = random.choice([300, 500, 800, 1200, 2500])
    rating = round(random.uniform(2.5, 4.9), 1)
    votes = random.randint(50, 5000)
    
    restaurant = {
        "Restaurant Name": f"{random.choice(names_prefix)} {random.choice(names_suffix)}",
        "Area": area_name,
        "Cuisine": random.choice(cuisines),
        "Cost for Two": cost,
        "Rating": rating,
        "Votes": votes,
        "Latitude": lat,
        "Longitude": lon
    }
    data.append(restaurant)

df = pd.DataFrame(data)
df.to_csv("hyderabad_restaurants.csv", index=False)
print("Data Generated Successfully!")