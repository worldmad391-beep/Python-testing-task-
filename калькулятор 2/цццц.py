x = input("введите числа")
parts = x.split()
if len (parts) !=3:
    raise Exception("неверный формат")
a, operator, b = parts
a=int(a)
b=int(b)
if a < 1 or a > 10 or b < 1 or  b > 10:
    raise Exception("числа должны быть от 1 до 10 ")
if operator not in ["+","-","*","/"]:
    raise Exception("неверная операция")
if operator == "+":
    result = a+b
elif operator == "-":
    result= a - b
elif operator =="*":
    result = a * b
elif operator =="/":
    result = a // b
print(result)
