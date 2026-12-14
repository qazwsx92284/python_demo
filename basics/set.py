# set in python is a collection of unordered, unique elements. It is mutable, meaning you can add or remove elements from it. Sets are commonly used for membership testing, removing duplicates from a sequence, and performing mathematical operations like union, intersection, and difference.
essential_spices = {"cinnamon", "cardamom", "cloves", "black pepper", "nutmeg"}
optional_spices = {"cinnamon", "cloves", "ginger"}

all_spices = essential_spices.union(optional_spices) # union() returns a new set that contains all the unique elements from both sets. The original sets remain unchanged.
# also can be represention of union is using the | operator. all_spices = essential_spices | optional_spices
print(f"All spices: {all_spices}")

common_spices = essential_spices.intersection(optional_spices) # intersection() returns a new set that contains only the elements that are present in both sets. The original sets remain unchanged.
# also can be represention of intersection is using the & operator. common_spices = essential_spices & optional_spices
print(f"Common spices: {common_spices}")

only_in_essential = essential_spices.difference(optional_spices) # difference() returns a new set that contains the elements that are present in the first set but not in the second set. The original sets remain unchanged.
# also can be represention of difference is using the - operator. only_in_essential = essential_spices - optional_spices
print(f"Only in essential spices: {only_in_essential}")

print(f"Is 'ginger' in essential spices? {'ginger' in essential_spices}") # membership testing. The in operator checks if an element is present in a set and returns True or False.