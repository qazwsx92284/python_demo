sugar_amount = 2
print(f"Initial sugar: {sugar_amount} teaspoons")

# to find id of 2, id() is built-in function that returns the identity of an object. 
# The identity is unique and constant for this object during its lifetime. In CPython, this is the address of the object in memory.
print(f"ID of 2: {id(2)}")
# sugar_amount = 2
print(f"ID of 12: {id(12)}")

# below mutable objects (changable)
spice_mix = set()
print(f"Initial spice mix id: {id(spice_mix)}")
print(f"Initial spice mix: {spice_mix}")
spice_mix.add("cinnamon")
print(f"Spice mix after adding cinnamon: {spice_mix}, id: {id(spice_mix)}")
print(f"After addition, spice mix: {spice_mix}")

# Integer
black_tea_grams = 14
ginger_tea_grams = 7

total_grams = black_tea_grams + ginger_tea_grams
print(f"Total grams of tea: {total_grams}")

remaining_grams = black_tea_grams - ginger_tea_grams
print(f"Remaining grams of tea: {remaining_grams}")

# division
milk_liters = 7
servings = 4
milk_per_serving = milk_liters / servings
print(f"Milk per serving: {milk_per_serving} liters")

# use // operator for integer division 몫만쓰고 싶을때 
total_tea_bags = 7
pots = 4
tea_bags_per_pot = total_tea_bags // pots 
print(f"Tea bags per pot: {tea_bags_per_pot}")

# remainder, use % operator
total_cardamom_pods = 10
pods_per_cup = 3
leftover_pods = total_cardamom_pods % pods_per_cup
print(f"Leftover cardamom pods: {leftover_pods}")

# ** is used for exponentiation. 2 ** 3 = 2 x 2 x 2 = 8
base_flavor_strenghth = 2
scale_factor = 3
powerful_flavor = base_flavor_strenghth ** scale_factor
print(f"Powerful flavor strength: {powerful_flavor}")

# in Python, underscores can be used in numeric literals for better readability. For example, 1_000_000 is the same as 1000000.
total_tea_leaves_harvested = 1_000_000_000

# boolean. true represents a value of 1, and false represents a value of 0.
is_boiling = True
is_steeping = False
stir_count = 5
total_actions = stir_count + is_boiling + is_steeping # upcasting is done automatically in Python, so True is treated as 1 and False as 0 in arithmetic operations.
print(f"Total actions: {total_actions}")

milk_present = 0 # representing False, no milk present. None also represents False in boolean context. 11 or ""Hello" would represent True in boolean context.
print(f"Is milk present? {bool(milk_present)}") # converting integer to boolean using bool() function

# logical operators: and, or, not
water_hot = True
tea_added = False

can_serve_tea = water_hot and tea_added
print(f"Can serve tea? {can_serve_tea}")

# real numbers means floating-point numbers in Python. They are represented using the float data type. For example, 3.14 is a floating-point number.
import sys
from fractions import Fraction # now you can use Fraction to represent rational numbers as fractions, which can help avoid precision issues with floating-point numbers.
from decimal import Decimal # now you can use Decimal to represent decimal numbers with arbitrary precision, which can help avoid precision issues with floating-point numbers.

ideal_temp = 95.5
current_temp = 95.49999999999999
print(f"Ideal temp: {ideal_temp}, Current temp: {current_temp}")
print(f"Difference: {ideal_temp - current_temp} ") # this will return a very small number, which is the difference between the two floating-point numbers. This is due to the way floating-point numbers are represented in memory, which can lead to precision issues.
print(sys.float_info) # this will return the maximum and minimum representable positive finite float values, as well as the precision of the float type in Python.
