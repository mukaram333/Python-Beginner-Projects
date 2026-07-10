print(">> WELCOME TO THE MAS BILL GENERATOR <<")
print()

items=int(input("How many items: "))
print()
total=0
names = []
prices = []
for j in range(items):
    name=input("Enter name of the item: ")
    names.append(name)
    print()
    price=int(input("Enter Price of the item: "))
    prices.append(price)
    total=total+price
print()
print(f" |ITEMS: {names} | \n |PRICES: Rs.{prices} | \n | items:{items} | total: Rs.{total}")
print()
print("😊 THANKS FOR USING 😊")
