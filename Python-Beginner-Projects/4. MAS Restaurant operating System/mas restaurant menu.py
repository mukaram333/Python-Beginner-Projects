print("☕ WELCOME TO THE MAS RESTURANT ☕")
print()

order=int(input("What would you like to have: \n 1.Pizza \n 2.Burgers & Sandwiches \n 3.Fast Food \n 4.Drinks \n Select 1 to 4 \n"))
#Pizzas
smallPizza= 600
medPizza=1300
largePizza=1800

#Burgers
ZingerBurger=  500
ChickenBurger=  450  
CheeseBurger= 550
ClubSandwich=  600

#Fast Food
Hotdog= 350
ChickenWings= 120
FriesSmall=250
FriesLarge= 450

#Drinks
Coke500ml=150
Dew500ml=150
Water500ml=100
Milkshake= 350

if order==1:
    print(" 1.Small Pizza= Rs.600 \n 2.Medium Pizza=Rs.1300 \n 3.large Pizza=Rs.1800")
    pizzaorder=int(input("Select any Number: "))
    if pizzaorder==1:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",smallPizza*quantity )
    elif pizzaorder==2:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",medPizza*quantity )
    elif pizzaorder==3:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",largePizza*quantity )
    else:
        print("Invalid choice")
elif order==2:
    print(" 1.Zinger Burger=  Rs.500 \n 2.Chicken Burger= Rs.450 \n 3.Cheese Burger= Rs.550 \n 4.Club Sandwich= Rs.600")
    burgerorder=int(input("Select any Number: "))
    if burgerorder==1:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",ZingerBurger*quantity )
    elif burgerorder==2:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",ChickenBurger*quantity )
    elif burgerorder==3:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",CheeseBurger*quantity )
    elif burgerorder==4:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",ClubSandwich*quantity )
    else:
        print("Invalid choice")
elif order==3:
    print(" 1.Hotdog= Rs.350 \n 2.Chicken Wings= Rs.120 \n 3.Fries Small= Rs.250 \n 4.Fries Large= Rs.450 ")
    fastfoodorder=int(input("Select Any Number: "))
    if fastfoodorder==1:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",Hotdog*quantity )
    elif fastfoodorder==2:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",ChickenWings*quantity )
    elif fastfoodorder==3:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",FriesSmall*quantity )
    elif fastfoodorder==4:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",FriesLarge*quantity )
    else:
        print("Invalid choice")
elif order==4:
    print(" 1.Coke 500ml=Rs.150 \n 2.Dew 500ml=Rs.150 \n 3.Water 500ml=Rs.100 \n 4.Milkshake= Rs.350")
    drinkorder=int(input("Select Any Number: "))
    if drinkorder==1:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",Coke500ml*quantity )
    elif drinkorder==2:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",Dew500ml*quantity )
    elif drinkorder==3:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",Water500ml*quantity )
    elif drinkorder==4:
        quantity=int(input("Quantity: "))
        print("Your total Bill is: Rs.",Milkshake*quantity )
    else:
        print("Invalid choice")

print("THANKS FOR SHOPPING PLEASE COME AGAIN")