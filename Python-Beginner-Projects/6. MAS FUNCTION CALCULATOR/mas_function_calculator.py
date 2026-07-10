def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b
def per(a, b): return a / b * 100


num1 = eval(input("Enter First number: "))
op = input("Operator + - * / %: ")
num2 = eval(input("Enter Second Number: "))
if op=="+": print(add(num1, num2))
elif op=="-": print(sub(num1, num2))
elif op=="*": print(mul(num1, num2))
elif op=="/": print(div(num1, num2))
elif op=="%": print(per(num1, num2))
