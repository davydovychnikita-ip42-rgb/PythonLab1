a=float(input("Введіть перше число: "))
if a%2.0==0:
    print("Число ", a, " парне")
else:
    print("Число ", a, " непарне")
b=float(input("Введіть друге число: "))
if b%2.0==0:
    print("Число ", b, " парне")
else:
    print("Число ", b, " непарне")
print()
print("Сума: ",a+b)
print("Різниця: ",a-b)
print("Добуток: ",a*b)
if b!=0:
    print("Частка: ",a/b)
else:
    print("Друге число не може дорівнювати 0")
