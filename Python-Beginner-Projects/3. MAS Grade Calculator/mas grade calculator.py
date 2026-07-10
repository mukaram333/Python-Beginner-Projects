#grade calculator

#Welcoming to Software
print("📱📱 Welcome to the MAS GRADE CALCULATOR 📱📱")


#Taking subject marks as input
bookname1=input("ENTER NAME OF BOOK ")
sub1=int(input("Obtained Marks  "))
totalsub1=int(input("Total Marks  "))
percent1=(sub1/totalsub1)*100
print()
bookname2=input("ENTER NAME OF BOOK ")
sub2=int(input("Obtained Marks  "))
totalsub2=int(input("Total Marks  "))
percent2=(sub2/totalsub2)*100
print()
bookname3=input("ENTER NAME OF BOOK ")
sub3=int(input("Obtained Marks  "))
totalsub3=int(input("Total Marks  "))
percent3=(sub3/totalsub3)*100
print()
bookname4=input("ENTER NAME OF BOOK ")
sub4=int(input("Obtained Marks  "))
totalsub4=int(input("Total Marks  "))
percent4=(sub4/totalsub4)*100
print()
bookname5=input("ENTER NAME OF BOOK ")
sub5=int(input("Obtained Marks  "))
totalsub5=int(input("Total Marks  "))
percent5=(sub5/totalsub5)*100
print()
bookname6=input("ENTER NAME OF BOOK ")
sub6=int(input("Obtained Marks  "))
totalsub6=int(input("Total Marks  "))
percent6=(sub6/totalsub6)*100
print()
bookname7=input("ENTER NAME OF BOOK ")
sub7=int(input("Obtained Marks  "))
totalsub7=int(input("Total Marks  "))
percent7=(sub7/totalsub7)*100
print()
bookname8=input("ENTER NAME OF BOOK ")
sub8=int(input("Obtained Marks  "))
totalsub8=int(input("Total Marks  "))
percent8=(sub8/totalsub8)*100
print()


#CREATING A F
def calculateGrade(a):
    if a>=80 and a<=100:
        grade="A+"
    elif a>=70 and a<80:
        grade="A"
    elif a>=60 and a<70:
        grade="B"
    elif a>=50 and a<60:
        grade="C"
    elif a>=40 and a<50:
        grade="D"
    else:
        grade="F"
    return grade


#calculating and printing obtained marks 
obtmarks=(sub1+sub2+sub3+sub4+sub5+sub6+sub7+sub8)
print("You have obtained ",obtmarks,"Marks")

print()
#calculating and printing Total marks 
totmarks=(totalsub1+totalsub2+totalsub3+totalsub4+totalsub5+totalsub6+totalsub7+totalsub8)
print("total marks = ",totmarks)

print()
#calculating and printing Percentage
percent=(obtmarks/totmarks)*100
print("Percentage = ",percent)



print()
#printing the output
print(f" Marks you obtained \n {bookname1} = {sub1} out of {totalsub1} and grade is {calculateGrade(percent1)} \n {bookname2} = {sub2} out of {totalsub2} and grade is {calculateGrade(percent2)} \n {bookname3} = {sub3} out of {totalsub3} and grade is {calculateGrade(percent3)} \n {bookname4} = {sub4} out of {totalsub4} and grade is {calculateGrade(percent4)} \n {bookname5} = {sub5} out of {totalsub5} and grade is {calculateGrade(percent5)} \n {bookname6} = {sub6} out of {totalsub6} and grade is {calculateGrade(percent6)} \n {bookname7} = {sub7} out of {totalsub7} and grade is {calculateGrade(percent7)} \n {bookname8} = {sub8} out of {totalsub8} and grade is {calculateGrade(percent8)} ")

print()
print("YOUR OVERALL GRADE IS: ", calculateGrade(percent))

print()
print("THANKS FOR USING")
