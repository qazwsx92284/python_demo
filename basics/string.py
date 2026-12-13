chai_type = "Ginger Chai"
customer_name = "Alice"
print(f"Order for {customer_name}: {chai_type} pleaese.")

chai_description = "A warm and spicy beverage made with black tea, ginger, and a blend of aromatic spices."
# Indexing and slicing strings. 

# Slicing: [start:end:step] end is exclusive, step is optional. If step is not provided, it defaults to 1.
print(f"First 5 characters of chai description: {chai_description[:5]}") # first 5 characters. empty start index means start from the beginning of the string. end index is exclusive, so it will return characters from index 0 to 4.
print(f"First 5 characters of chai description: {chai_description[0:5]}") # first 5 characters, 0 can be omitted
print(f"First 5 characters with step of 2: {chai_description[:5:2]}") # first 5 characters, step of 2
print(f"Last 5 characters of chai description: {chai_description[-5:]}") # last 5 characters. - represents counting from the end of the string. -1 is the last character, -2 is the second last character, and so on.
print(f"Characters from index 5 to 10 of chai description: {chai_description[5:10]}") # characters from index 5 to 10
print(f"Characters from index 10 to the end: {chai_description[10:]}") # empty end index means go till the end of the string
print(f"Last word: {chai_description[::-1]}") # reverse the string using step of -1

label_text = "spá"
encoded_label = label_text.encode("utf-8") # encoding the string to bytes using utf-8 encoding
print(f"Non encoded label: {label_text}")
print(f"Encoded label: {encoded_label}")
decoded_label = encoded_label.decode("utf-8") # decoding the bytes back to string using utf-8 encoding
print(f"Decoded label: {decoded_label}")