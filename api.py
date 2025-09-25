import json
# JSON string
emp = '{"id":"09", "name": "Nitin", "department":"Finance"}'
print("This is JSON", type(emp))
print(emp)
print("\nNow convert from JSON to Python")

# Convert string to Python dict
d = json.loads(emp)
print("Converted to Python", d)
print("type of python obj", type(d))


print("\nNow Convert from Python to JSON")

# Convert Python dict to JSON
#🔹 What indent does
#It tells json.dumps() how many spaces to use for indentation when formatting nested JSON objects or arrays.
#Without indent, the JSON is dumped in one single line (compact).
#With indent, the JSON is more human-readable because it adds line breaks and spaces.
obj = json.dumps(d, indent=10)
print("Converted to JSON", type(obj))
print(obj)

import requests
URL = "http://maps.googleapis.com/maps/api/geocode/json"

# location given here
location = "delhi technological university"

# defining a params dict for the parameters to be sent to the API
PARAMS = {'address':location}

# sending get request and saving the response as response object
r = requests.get(url = URL, params = PARAMS)

# extracting data in json format
data = r.json()
print(data)
