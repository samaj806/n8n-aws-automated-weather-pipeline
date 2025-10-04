# Python Node: Generate Cities
cities = ["Paris", "London", "New York", "Lagos"]  # edit your cities here
items = []

for city in cities:
    items.append({"json": {"city": city}})

# Always return like this in n8n Python node
return items
