# In python, list is like array in other programming languages. It is a collection of items that are ordered and changeable(mutable). Lists are written with square brackets.
ingredients = ["tea leaves", "water", "milk", "sugar", "spices"]
ingredients.append("honey") # add an item to the end of the list
print(f"Ingredients: {ingredients}")
ingredients.remove("sugar") # remove an item from the list
print(f"Ingredients after removing sugar: {ingredients}")

spice_optinos = ["cinnamon", "cardamom", "cloves", "black pepper", "nutmeg"]
chai_spices = ["water", "milk"]

chai_spices.extend(spice_optinos) # add multiple items to the end of the list
print(f"Chai spices: {chai_spices}")

chai_spices.insert(2, "ginger") # insert an item at a specific index. append() adds an item to the end of the list, while insert() allows you to specify the index where you want to add the item.
print(f"Chai spices after inserting ginger: {chai_spices}")

last_added = chai_spices.pop() # remove and return the last item from the list. If you want to remove an item at a specific index, you can pass the index as an argument to pop(). If no index is specified, it removes and returns the last item in the list.
print(f"Last added spice: {last_added}")
print(f"Chai spices after popping last added spice: {chai_spices}")
chai_spices.sort() # sort the list in ascending order. If you want to sort the list in descending order, you can pass the reverse=True argument to the sort() method.
print(f"Chai spices after sorting: {chai_spices}")
chai_spices.reverse() # reverse the order of the list. If you want to sort the list in descending order, you can pass the reverse=True argument to the sort() method.
print(f"Chai spices after reversing: {chai_spices}")

sugar_amounts = [1, 2, 3, 4, 5]
print(f"Maximum sugar amount: {max(sugar_amounts)}")
print(f"Minimum sugar amount: {min(sugar_amounts)}")
print(f"Total sugar amount: {sum(sugar_amounts)}")

# operator overloading. In Python, the + operator can be used to concatenate two lists. When you use the + operator with two lists, it creates a new list that contains all the elements from both lists.
base_liquids = ["water", "milk"]
flavorings = ["sugar", "honey", "spices"]
full_liquids = base_liquids + flavorings
print(f"Full liquids: {full_liquids}")

strong_brew = ["black tea"] * 3
print(f"Strong brew: {strong_brew}")
strong_brew = ["green tea", "ginger tea"] * 2
print(f"Strong brew: {strong_brew}")

from operator import itemgetter
# itemgetter is a function that takes one or more indices and returns a callable that fetches
# the items at those indices from its operand. It is often used for sorting or grouping data based on specific fields.
tea_orders = [
    {"customer": "Alice", "tea": "Ginger Chai", "sugar": 2},
    {"customer": "Bob", "tea": "Masala Chai", "sugar": 1},
    {"customer": "Charlie", "tea": "Green Tea", "sugar": 0},]

itemgetter_sugar = itemgetter("sugar")
print(f"Itemgetter for sugar: {itemgetter_sugar}")
print(f"Itemgetter for sugar: {itemgetter_sugar(tea_orders[0])}") # returns the value of the "sugar" key from the first dictionary in the tea_orders list.
sorted_tea_orders = sorted(tea_orders, key=itemgetter_sugar)
print(f"Tea orders sorted by sugar amount: {sorted_tea_orders}") # returns a new list of dictionaries sorted by the value of the "sugar" key in ascending order. The original tea_orders list remains unchanged.

# bytearray is a mutable sequence of bytes. It is similar to bytes, but it can be modified after creation. You can create a bytearray from a string by encoding it to bytes using the encode() method, or you can create an empty bytearray and append bytes to it.
raw_spice_data = bytearray(b"CINNANON")
raw_spice_data.replace(b"CINNA", b"CARD") # This return a new bytearray with the specified bytes replaced, but it does not modify the original bytearray in place. To modify the original bytearray, you can use slicing or the extend() method.
raw_spice_data = raw_spice_data.replace(b"CINNA", b"CARD") # so we need to store the result back to the variable to see the change.
print(f"bytearray: {raw_spice_data}") 
