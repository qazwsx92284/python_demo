# tuples are immutable sequences, typically used to store collections of heterogeneous data (such as the 2-tuples produced by the enumerate() built-in) and also used for cases where an immutable sequence of homogeneous data is needed (such as allowing storage in a set or dict instance).
# tuple creation
masala_spicies = ("cinnamon", "cardamom", "cloves", "black pepper", "nutmeg") 
# get values from tuple
(spice1, spice2, spice3, spice4, spice5) = masala_spicies
print(f"Spice 1: {spice1}, Spice 2: {spice2}, Spice 3: {spice3}, Spice 4: {spice4}, Spice 5: {spice5}")

ginger_ratio, cardamom_ratio = 2, 1 # 2 will be assigned to ginger_ratio and 1 will be assigned to cardamom_ratio becuase behind the scenes, Python creates a tuple (2, 1) and unpacks it into the two variables. This is known as tuple unpacking.
print(f"Ginger ratio: {ginger_ratio}, Cardamom ratio: {cardamom_ratio}")
ginger_ratio, cardamom_ratio = cardamom_ratio, ginger_ratio # swapping values using tuple unpacking. Behind the scenes, Python creates a temporary tuple (cardamom_ratio, ginger_ratio) and unpacks it into the two variables.
print(f"Ginger ratio: {ginger_ratio}, Cardamom ratio: {cardamom_ratio}")

# membership
print(f"Is 'cinnamon' in masala_spicies? {'cinnamon' in masala_spicies}")
print(f"Is 'saffron' in masala_spicies? {'saffron' in masala_spicies}")