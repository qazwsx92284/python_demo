order = input("what would you like to order?")
MENU = {
    "cookies" : {"chocolate", "oatmeal", "peanut butter"},
    "drinks" : {"chai", "coffee", "juice", "salmosa"}
}

AVAILABLE_ITEMS = set().union(*MENU.values())
print(f"Available items: {AVAILABLE_ITEMS}")
if order.lower() in AVAILABLE_ITEMS:
    print(f"Your order of {order} is available.")
else:
    print(f"Sorry, we don't have {order} available.")