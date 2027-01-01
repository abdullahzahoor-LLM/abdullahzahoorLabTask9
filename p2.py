
def calculate_bill(name, quantity, price):
    total = quantity * price

    if total > 50000:
        discount = total * 0.10
    else:
        discount = 0

    final_amount = total - discount

    print(name, quantity, price, total, discount, final_amount)


customers = [
    ("Ali", 4, 15000),
    ("Sara", 3, 18000),
    ("Omar", 2, 12000)
]

for name, quantity, price in customers:
    calculate_bill(name, quantity, price)
