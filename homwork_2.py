import math

a = int(input("შეიყვანეთ პირველი კათეტის სიგრძე: "))
b = int(input("შეიყვანეთ მეორე კათეტის სიგრძე: "))

hipotenuza = math.sqrt(a**2 + b**2)
fartobi = a * b / 2

print("ჰიპოთენუზა:", hipotenuza)
print("ფართობი:", fartobi)