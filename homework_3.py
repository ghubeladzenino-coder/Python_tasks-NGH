sentence = "Python is an interesting programming language"
print(len(sentence))
print(sentence[:10])
print(sentence[-10:])

updated = sentence.replace("interesting", "powerful")
print(updated.upper())
print(updated.lower())


name = input("Enter your name: ")
surname = input("Enter your surname: ")
age = input("Enter your age: ")
city = input("Enter your city: ")
favorite_language = input("Enter your favorite programming language: ")
hobby = input("Enter your hobby: ")

print("========== MY PROFILE ==========")
print()
print("Name:", name, surname)
print("Age:", age)
print("City:", city)
print("Favorite programming language:", favorite_language)
print("Hobby:", hobby)
print()
print("=================================")