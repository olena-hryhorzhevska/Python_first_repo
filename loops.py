# Flow of execution - потік виконання

# if <умова>:
#     <тіло if-блоку>
# else:
#     <тіло else-блоку>


num = 11

if num > 10:
    print("num більше за 10")
else:
    print("num не більше за 10")


# x = int(input('Введіть число: '))

# if x % 2 == 0:
#     print(f"Число {x} є парним.")
# else:
#     print(f"Число {x} є непарним.")


# a = input('Введіть число ')
# a = int(a)
# if a > 0:
#     print('Число додатне')
# elif a < 0:
#     print("Число від'ємне")
# else:
#     print('Це число - нуль')

money = 1
if money:
    print(f"You have {money} on your bank account")
else:
    print("You have no money and no debts")

result = None
if result:
    print(result)
else:
    print("Result is None, do something")


# user_name = input("Enter your name: ")

# if user_name:
#     print(f"Hello {user_name}")
# else:
#     print("Hi Anonym!")


a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)  # True
print(a is c)  # False

name = "Taras"
age = 22
has_driver_licence = True

if name and age >= 18 and has_driver_licence:
    print(f"User {name} can rent a car")


# num = int(input("Введіть число: "))
# length = len(str(num))

# if length == 2 and num % 2 == 0:
#     print("Парне двозначне число")
# else:
#     print("Ні")


num = 15

if num % 3 == 0 and num % 5 == 0:
    print("FizzBuzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
else:
    print(num)


# x = int(input("X: "))
# y = int(input("Y: "))

# if x == 0:
#     print("X can`t be equal to zero")
#     x = int(input("X: "))

# result = y / x
# print(f"Result: {result}")



# if x >= 0:
#     if y >= 0:  # x > 0, y > 0
#         print("Перша чверть")
#     else:  # x > 0, y < 0
#         print("Четверта чверть")
# else:
#     if y >= 0:  # x < 0, y > 0
#         print("Друга чверть")
#     else:  # x < 0, y < 0
#         print("Третя чверть")

is_nice = False
state = "nice" if is_nice else "not nice"
print(f"State is {state}")

some_data = None
msg = some_data or "Не було повернено даних"
print(msg)


# some_data = ""
# if some_data or input("Введи данные: "):
#     print("Данные есть")


fruit = "apple"
match fruit:
    case "apple":
        print("This is an apple.")
    case "banana":
        print("This is a banana.")
    case "orange":
        print("This is an orange.")
    case _:
        print("Unknown fruit.")


point = (1, 0)
match point:
    case (0, 0):
        print("Точка в центрі координат")  
    case (0, y):
        print(f"Точка лежить на осі Y: y={y}")  
    case (x, 0):
        print(f"Точка лежить на осі X: x={x}") 
    case (x, y):
        print(f"Точка має координати:  x={x}, y={y}") 
    case _:
        print("Це не точка")


pets = ["dog", "fish", "cat"]
match pets:
    case ["dog", "cat", _]:
        # Випадок, коли є і собака, і кіт
        print("There's a dog and a cat.")
    case ["dog", _, _]:
        # Випадок, коли є тільки собака
        print("There's a dog.")
    case _:
        # Випадок для інших комбінацій
        print("No dogs.")


# fruit = 'apple'
# for char in fruit:
#     print(char)


# alphabet = "abcdefghijklmnopqrstuvwxyz"
# for char in alphabet:
#     print(char, end=" ")


# some_iterable = ["a", "b", "c"]
# for i in some_iterable:
#     print(i)


# odd_numbers = [1, 3, 5, 7, 9]
# for i in odd_numbers:
#     print(i ** 2)


# # Зчитування рядка від користувача
# user_input = input("Введіть рядок: ")

# # Ініціалізація змінних для підрахунку символів та пробілів
# total_chars = len(user_input)  # загальна кількість символів у рядку
# space_count = 0  # кількість пробілів

# # Підрахунок кількості пробілів
# for char in user_input:
#     if char == " ":
#         space_count += 1

# # Виведення результатів
# print(f"Загальна кількість символів у рядку: {total_chars}")
# print(f"Кількість пробілів у рядку: {space_count}")



# k = 0
# while k < 10:
#     k = k + 1
#     print(k)


# a = 0
# while True:
#     print(a)
#     if a >= 20:
#         break
#     a = a + 1


# while True:
#     user_input = input()
#     print(user_input)
#     if user_input == "exit":
#         break


# a = 0
# while a < 6:
#     a = a + 1
#     if not a % 2:
#         continue
#     print(a)


# for i in range(1, 10):
#     if i % 2 == 0:
#         print(f”{i} є парним числом.“)
#     else:
#         print(f”{i} є непарним числом.“)


# while True:
#     number = input("number = ")
#     number = int(number)
#     while True:
#         print(number)
#         number = number - 1
#         if number < 0:
#             break


# number = int(input("number = "))
# if number < 0:
#     break # This will raise a SyntaxError because 'break' cannot be used outside of a loop§


