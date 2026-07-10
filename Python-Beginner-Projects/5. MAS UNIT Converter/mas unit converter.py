#WELCOMING TO THE SOFTWARE
print("📱 WELCOME TO MAS UNIT CONVERTER 📱")

#ASKING WHAT TO CONVERT
for i in range(99999999):
    print("What would you like to convert today")
    print(" Press 1 for Lenght/Distance Conversion \n Press 2 for Weight/Mass Conversion \n Press 3 for Volume/Liquid Conversion \n Press 4 for Temperature Conversion \n Press 5 for Time Conversion")
    ask=int(input())

    #DISTANCE CONVERSION
    if (ask==1):
        print(" Press 1 to convert from inch to cm \n Press 2 to convert from foot to inches \n Press 3 to convert from meter to feet \n Press 4 to convert from Kilometer to miles \n Press 5 to convert from mile to kilometer ")
        lenght=int(input())
        if lenght==1:
            inches=int(input("Enter inch(es) "))
            convert=inches*2.54
            print(convert,"cm")
        elif lenght==2:
            foot=int(input("Enter foot(feet) "))
            convert=foot*12
            print(convert,"inches")
        elif lenght==3:
            meter=int(input("Enter Meter(s) "))
            convert=meter*3.28
            print(convert,"ft")
        elif lenght==4:
            km=int(input("Enter kilometer "))
            convert=km*0.62
            print(convert,"miles")
        else:
            mile=int(input("Enter miles "))
            convert=mile*1.61
            print(convert,"km")
        

        #WEIGHT CONVERSION
    if ask==2:
        print(" Press 1 to convert from Kilogram to pounds \n Press 2 to convert from Pounds to Kilogram \n Press 3 to convert from Gram to Ounces \n Press 4 to convert from Kilogram to gram ")
        weight=int(input())
        if weight==1:
            kg=int(input("Enter Kilogram "))
            convert=kg*2.205
            print(convert,"lb")
        elif weight==2:
            pound=int(input("Enter Pounds "))
            convert=pound*0.454
            print(convert,"kg")
        elif weight==3:
            gram=int(input("Enter grams "))
            convert=gram*0.035
            print(convert,"oz")
        else:
            kilo=int(input("Enter Kilogram"))
            convert=kilo*1000
            print(convert,"grams")
        
        #VOLUME CONVERSION
    if (ask==3):
        print(" Press 1 to convert from liter to Cups \n Press 2 to convert from gallon to liters \n Press 3 to convert from ML to teaspoons \n Press 4 to convert from Liter to ML ")
        volume=int(input())
        if volume==1:
            liter=int(input("Enter Liter "))
            convert=liter*4.23
            print(convert,"cups")
        elif volume==2:
            gallon=int(input("Enter gallon "))
            convert=gallon*3.785
            print(convert,"L")
        elif volume==3:
            ml=int(input("Enter ML "))
            convert=ml*0.2
            print(convert,"tsp")
        else:
            ltr=int(input("Enter Liters"))
            convert=ltr*1000
            print(convert,"ML")
        
    #TEMPERATURE CONVERSION
    if ask==4:
        print(" Press 1 to convert from C to F \n Press 2 to convert from C to K \n Press 3 to convert from F to K ")
        temp=int(input())
        if temp==1:
            c=int(input('Enter Celcius '))
            convert=(c*9/5)+32
            print(convert,"F")
        elif temp==2:
            cel=int(input("Enter Celcius"))
            convert=cel+273.15
            print(convert,"K")
        elif temp==3:
            f=int(input("Enter Fahrenheit"))
            convert=(f+459.67)*5/9
            print(convert,"K")

    #TIME CONVERSION
    if ask==5:
        print(" Press 1 to convert from Minute to seconds \n Press 2 to convert from hour to minutes \n Press 3 to convert from day to hours ")
        time=int(input())
        if time==1:
            min=int(input("Enter minutes"))
            convert=min*60
            print(convert,"s")
        elif time==2:
            hour=int(input("Enter hours"))
            convert=hour*60
            print(convert,"mins")
        elif time==3:
            day=int(input("Enter Days"))
            convert=day*24
            print(convert,"hours")



    print()
    