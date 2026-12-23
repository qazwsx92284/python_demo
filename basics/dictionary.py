# dictionary in python is a collection of key-value pairs. It is unordered, changeable, and indexed. Dictionaries are written with curly brackets, and they have keys and values.
chai_order = dict(type="Masala Chai", size="Large", sugar=2, milk=True)
print(f"Chai Order: {chai_order}")

chai_recipe = {}
chai_recipe["base"] = "black tea" # key = base and value = black tea
chai_recipe["liquids"] = ["water", "milk"]

print(f"Chai recipe: {chai_recipe}")
print(f"Recipe base: {chai_recipe['base']}")

del chai_recipe["base"] # delete the key-value pair with key = base
print(f"Chai recipe after deleting base: {chai_recipe}")

print(f"is sugar in chai recipe? {'sugar' in chai_recipe}") # membership testing. The in operator checks if a key is present in a dictionary and returns True or False.

chai_order = { "type": "Ginger chai", "size": "Medium", "sugar": 1, "milk": True }

print(f"order details (key): {chai_order.keys()}") # returns a view object that displays a list of all the keys in the dictionary.
print(f"order details (value): {chai_order.values()}") # returns a view object
print(f"order details (items): {chai_order.items()}") # returns a view object that displays a list of all the key-value pairs in the dictionary as tuples.

last_item = chai_order.popitem() # removes the last inserted key-value pair from the dictionary and returns it as a tuple.
print(f"last item removed from order: {last_item}")

extra_spices = {"cardamom": 1, "cinnamon": 1, "ginger": "sliced"}
chai_recipe.update(extra_spices) # adds the key-value pairs from extra_spices to chai_recipe. If a key already exists, its value will be updated.
print(f"Chai recipe after adding extra spices: {chai_recipe}")

#chai_customer_name = chai_order["customer_note"] # if we want to access a key that doesn't exist, it will raise a KeyError. To avoid this, we can use the get() method which returns None if the key doesn't exist.
chai_customer_note = chai_order.get("customer_note", "No special instructions") # if the key doesn't exist, it will return the default value provided as the second argument.
print(f"Customer note: {chai_customer_note}")