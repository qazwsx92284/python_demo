tea_size = input("Enter the size of the tea (small/medium/large): ").lower()
tea_number = int(input("Enter the number of teas you want to order: "))

PRICES = {"small": 10, "medium": 15, "large": 20}
SIZE_NAMES = {"small": ["s", "sm"], "medium": ["m", "med"], "large": ["l","lg"]}
ALIASES = {alias: size for size, names in SIZE_NAMES.items() for alias in names} # dict comprehension
tea_size = ALIASES.get(tea_size, tea_size) # "s" -> "small", 없으면 그대로

if tea_size in PRICES:
    print(f"Your order is {tea_number} {tea_size} size tea. Your total is {PRICES.get(tea_size) * tea_number}")
else:
    print("Wrong size. Please enter correct size.")


"""
ALIASES = {alias: size for size, names in SIZE_NAMES.items() for alias in names}

dict comprehension 이라고 불림 띄어서 분해해보면 밑에처럼

ALIASES = {
    alias: size                              # ③ 이 모양으로 저장
    for size, names in SIZE_NAMES.items()    # ① 사이즈를 하나씩 꺼냄
    for alias in names                       # ② 그 안의 별명을 하나씩 꺼냄
}

밑에 코드랑 같음

ALIASES = {}
for size, names in SIZE_NAMES.items():   # "small", ["s", "sm", "sml"]
    for alias in names:                  # "s", "sm", "sml"
        ALIASES[alias] = size            # ALIASES["s"] = "small"
"""