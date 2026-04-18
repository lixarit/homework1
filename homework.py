# name = input("Введіть ваше імʼя: ")
# age = input("Введіть ваш вік: ")
# print(f"Привіт {name}, тобі {age}!")

# age = int(input("Введіть ваш вік: "))
#
# if age > 18:
#     print("Вхід дозволено!")
# else:
#     print("Вхід заборонено!")

# import random
#
# number = random.randint(1, 10)
# attempts = 3
#
# while (attempts > 0):
#     guess = int(input("Вгадай число від 1 до 10: "))
#
#     if guess == number:
#         print("Вітаю! Ти вгадав число!")
#         break
#     elif guess > number:
#         print("Менше")
#     else:
#         print("Більше")
#
#     attempts -= 1
#
# if attempts == 0:
#     print(f"Ти програв. Загадане число було {number}")

# start = int(input("Введіть початкове число: "))
# end = int(input("Введіть кінцеве число: "))
#
# for i in range(start, end + 1):
#     print(i)

# n = int(input("Введіть число: "))
# factorial = 1
#
# for i in range(1, n + 1):
#     factorial *= i
#
# print(f"Факторіал числа {n} дорівнює {factorial}")

# score = int(input("Введіть кількість балів: "))

# if 0 <= score 67<= 49:
#     print("Незадовільно")
# elif 50 <= score <= 69:
#     print("Задовільно")
# elif 70 <= score <= 89:
#     print("Добре")
# elif 90 <= score <= 100:
#     print("Відмінно")
# else:
#     print("Некоректна кількість балів")

a = float(input("Введіть число a: "))
b = float(input("Введіть число b: "))
operation = input("Введіть дію (+, -, *, /): ")

if operation == "+":
    print(a + b)
elif operation == "-":
    print(a - b)
elif operation == "*":
    print(a * b)
elif operation == "/":
    if b == 0:
        print("Ділення на нуль")
    else:
        print(a / b)
else:
    print("Невідома операція")