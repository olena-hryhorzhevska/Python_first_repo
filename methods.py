
import code


print("Hello, World!")

print("This is a sample Python script.")

print("It demonstrates basic print statements and string output.")

print("You can also perform simple calculations:")
result = 5 + 3
print("The result of 5 + 3 is:", result)


fruits = ["apple", "banana", "cherry"]
fruits.append("date")
print("Here is a list of fruits:", fruits)

print('banana' in fruits)

word = 'World'
print(word.upper())

colors = 'red,blue,yellow'
print(colors.split(','))

print('Hello'[0])

# This is a comment in Python. Comments are ignored by the interpreter and are used to explain the code.

name = "Wendy's dog"
print("The name of the dog is:", name)

menu = ["pizza", "pasta", "salad"]
for i in menu:
    print("Menu item:", i)

# name = input("What's your name? ")
# print("Hello, ", name, "!")

print(menu.__len__())
print(len(menu))

print("Hello! " + name + ". How are you?")

def greet():
    return "Hello from the greet function,"

print(greet(), 'Lena')

# age = int(input("How old are you now? "))
# print("How old will you be next year?")
# print(age + 1)


# my_lucky_number = 8
# guess = int(input("Guess my lucky number: "))

# while my_lucky_number != guess:
#     guess = int(input("Oops! Not it. Try again: "))

# print("Congrats! You guessed it.")


numbers = [1, 2, 3]

result = map(lambda number: number * 2, numbers)
print(list(result))

number = 1.4532
print(round(number))

word = 'Lena'
print(word.upper())

nums = [1,2,3,4]
print(sum(nums))

age = 27
age_text = str(age)
print(age_text)
print(type(age_text))

welcome_message = 'hello. my name is lena. i am 27 years old'
print(welcome_message.title())


fruits = ["apple", "banana"]
fruits.insert(1, "orange")

print(fruits) 


numbers = [1, 2]
numbers.append([3, 4])

print(numbers) # [1, 2, [3, 4]]

numbers = [1, 2]
numbers.extend([3, 4]) # [1, 2, 3, 4]

print(numbers) 


person = {"name": "Olena", 
          "age": 27,
          'city': 'Olena'
          }

for values in person.values():
    if values == 'Olena':
      print(values)

print(person.keys())

color = ("red", "green", "blue")
print(color.index("green"))

s1 = 'Hello'
s2 = 'World'
print(s1 + ' ' + s2)  # Output: Hello World


s3 = 'Python'
hello_python = f'{s1}, {s3}!'
print(hello_python)  # Output: Hello, Python!

n = 5000
hours = n // (60 * 60)
minutes = (n - hours * 60 * 60) // 60
seconds = n - hours * 60 * 60 - minutes * 60

print(f"{n} seconds is equal to {hours} hours, {minutes} minutes, and {seconds} seconds.")

ratio = 10
result = 8 * (ratio + 5) - ratio ** 2

print(f"The result of the expression is: {result}")

ratio2 = -3 ** 2
print(f"The result of the expression is: {ratio2}")
ratio3 = (-3) ** 2
print(f"The result of the expression is: {ratio3}")



# Перерахуємо основні правила застосування операцій у порядку їх пріоритету:

# Дужки (): Вирази всередині дужок мають найвищий пріоритет і виконуються першими. Дужки можуть бути використані для зміни звичайного порядку виконання.
# Піднесення до степеня **: Наступним виконується піднесення до степеня.
# Унарні плюс + та мінус -. Далі йдуть операції унарного плюса та мінуса (наприклад, -5 або +3).
# Множення *, ділення /, цілочисельне ділення //, остача від ділення %: Ці операції мають однаковий пріоритет і виконуються після унарних операцій.
# Додавання + та віднімання -. Виконуються після операцій множення та ділення.
# Операції порівняння ==, !=, >, <, >=, <=: Виконуються після арифметичних операцій.
# Логічні операції not, and, or: В кінці виконуються логічні операції, де not має вищий пріоритет, ніж and, який, у свою чергу, має вищий пріоритет, ніж or.


# Встановлюємо ціни на продукти
price_per_croissant = 1.04
price_per_glass = 0.34
price_per_coffee_pack = 4.42

# Кількість кожного продукту
# num_croissants = int(input("Введіть кількість круасанів: "))
# num_glasses = int(input("Введіть кількість склянок: "))
# num_coffee_packs = int(input("Введіть кількість упаковок кави: "))

# Обчислення загальної вартості
# total_cost = num_croissants * price_per_croissant + \
#              num_glasses * price_per_glass + \
#              num_coffee_packs * price_per_coffee_pack

# Визначаємо кількість повних доларів і центів
# total_dollars = int(total_cost)
# total_cents = int(total_cost * 100)

# Вивід результату
# print(f"Загальна вартість у повних доларах: {total_dollars} доларів")
# print(f"Загальна вартість у центах: {total_cents} центів")


my_list = list()

empty_list = []
my_list = [1, "Hello", 3.14]
my_list.append(4)
print(my_list)  # Output: [1, 'Hello', 3.14, 4]
my_list.remove("Hello")
print(my_list)  # Output: [1, 3.14, 4]
print(my_list[-2]) 

chars = ['a', 'b', 'c']
last = chars.pop(1)
print(chars)  # Output: ['a', 'c']
print(last)  # Output: 'b'

chars = ['a', 'b', 'c']
numbers = [1, 2]
chars.extend(numbers)
print(chars)  # Output: ['a', 'b', 'c', 1, 2]

chars = ["a", "c"]
chars.insert(1, "b")
print(chars)  # Output: ['a', 'b', 'c']

chars = ['a', 'b']
chars.clear() # []
print(chars)  # Output: []

chars = ['a', 'b', 'c', 'd']
c_ind = chars.index('c')
print(c_ind)  # Output: 2

my_list = [1, 2, 3, 4, 2, 2, 5, 2]
count_2 = my_list.count(2)
print(count_2)  # Виведе 4, оскільки число 2 зустрічається 4 рази
# Якщо елемент відсутній у списку, count() поверне 0. 

my_list = [1, 2, 3, 4, 5]
print(len(my_list))


nums = [3, 1, 4, 1, 5, 9, 2]
nums.sort()
print(nums)  # Виведе [1, 1, 2, 3, 4, 5, 9]

nums.sort(reverse=True)
print(nums)  # Виведе [9, 5, 4, 3, 2, 1, 1]

words = ["banana", "apple", "cherry"]
words.sort(key=len)
print(words)  # Виведе ['apple', 'banana', 'cherry']

nums = [3, 1, 4, 1, 5, 9, 2]
sorted_nums = sorted(nums)
print(sorted_nums)  # Виведе [1, 1, 2, 3, 4, 5, 9]


sorted_nums_desc = sorted(nums, reverse=True)
print(sorted_nums_desc)  # Виведе [9, 5, 4, 3, 2, 1, 1]

words = ["banana", "apple", "cherry"]
sorted_words = sorted(words, key=len)
print(sorted_words)  # Виведе ['apple', 'banana', 'cherry']

chars =  ['a', 'b']
chars_copy = chars.copy()
print(chars_copy)  # Виведе ['a', 'b']

chars = ["banana", "apple", "cherry"]
chars.reverse()
print(chars)  # Виведе ['cherry', 'apple', 'banana']


my_dict = {"name": "Alice", 
           "age": 25, 
           "city": "New York"}

print(my_dict["name"])  # Виведе 'Alice'
print(my_dict["age"])   # Виведе 25
print(my_dict["city"])  # Виведе 'New York'

my_dict["age"] = 26  # Змінює вік на 26
my_dict["email"] = "alice@example.com"  # Додає нову пару ключ-значення
print(my_dict)

del my_dict["age"]
print(my_dict)


print("name" in my_dict)
print("age" in my_dict)


my_dict2 = {"name": "Alice", "age": 25}

age = my_dict2.pop("age")
print(age)      # 25
print(my_dict2)  # {'name': 'Alice'}

profile = {"name": "Anna", "age": 25}
new_data = {"city": "Toronto", "age": 26}

profile.update(new_data)

print(profile)
# {'name': 'Anna', 'age': 26, 'city': 'Toronto'}

# Method clear() removes all items from the dictionary.
profile.clear()
print(profile)  # Output: {}


my_dict = {"name": "Alice", "age": 25}
age = my_dict.get("age")  # Поверне 25
gender = my_dict.get("gender")  # Поверне None, оскільки "gender" немає в словнику
print(age)      # 25
print(gender)   # None


# name = my_dict["name"]  # Поверне 'Alice'
# gender = my_dict["gender"]  # Викличе KeyError, оскільки "gender" немає в словнику
# print(name)      # 'Alice'
# print(gender)    # KeyError


simple_list = [1, 2, 3, 4, 5, 5, 2]
no_dublicates = list(set(simple_list))
print(no_dublicates)  # Виведе [1, 2, 3, 4, 5]

a = set("hello")
print(a)  # Виведе {'h', 'e', 'l', 'o'}

numbers = {1, 2, 3}
numbers.add(4)
print(numbers)  # {1, 2, 3, 4}


numbers = {1, 2, 3}
numbers.remove(3)  # Викличе KeyError, оскільки 3 є в множині
print(numbers)  # {1, 2}

numbers = {1, 2, 3}
numbers.discard(2)  # Не викликає помилку, навіть якщо 2 немає в множині
print(numbers)  # {1, 3}


a = {1, 2, 3}
b = {3, 4, 5}

print(a.intersection(b))  # {3}
print(a & b)  # {3}

a = {1, 2, 3}
b = {3, 4, 5}
print(a.difference(b))  # {1, 2}
print(a - b)  # {1, 2}


a = {1, 2, 3}
b = {3, 4, 5}
print(a.symmetric_difference(b))  # {1, 2, 4, 5}
print(a ^ b)  # {1, 2, 4, 5}

a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))  # {1, 2, 3, 4, 5}
print(a | b)  # {1, 2, 3, 4, 5}

my_frozenset = frozenset([1, 2, 3, 4, 5])

a = frozenset([1, 2, 3])
b = frozenset([3, 4, 5])

union = a | b  # Об'єднання множин
intersection = a & b  # Перетин множин
difference = a - b  # Різниця множин
symmetric_difference = a ^ b  # Симетрична різниця

print(union)  # frozenset({1, 2, 3, 4, 5})
print(intersection)  # frozenset({3})
print(difference)  # frozenset({1, 2})
print(symmetric_difference)  # frozenset({1, 2, 4, 5})


my_tuple = (1, 2, 3)
my_tuple = 1, "Hello", 3.14

first_item = my_tuple[0]  # Отримати перший елемент

points = {
    (0, 0): "O",
    (1, 1): "A",
    (2, 2): "B"
}


# | | **Кортеж (`tuple`)** | **Множество (`set`)** |
# |---|---|---|
# | Порядок | Сохраняется | На порядок нельзя полагаться |
# | Повторы | Можно | Одинаковые элементы остаются в одном экземпляре |
# | Можно изменить после создания? | Нет | Да: можно добавлять и удалять элементы |
# | Доступ к элементу | По индексу, например `t[0]` | По индексу нельзя |
# | Запись | `(1, 2, 3)` | `{1, 2, 3}` |


s = "Hello world!"
print(s[0])# H
print(s[-1])# !


# s = "Hello world!"
# s[0] = "Q"# Тут буде викликано виняток (помилка) TypeError


s = "Hello" 
print(s.upper()) # Виведе 'HELLO'

s = "Some Text"
print(s.lower())  # Виведе 'some text'

s = "Bill Jons"
print(s.startswith("Bi"))  # Виведе True

s = "hello.jpg"
print(s.endswith("jpg"))  # Виведе True

s = "hello world".capitalize()  # Результат: "Hello world"
print(s)  # Виведе "Hello world"

s = "hello world".title()  # Результат: "Hello World"
print(s)  # Виведе "Hello World"

"123".isdigit()  # True
"hello".isalpha()  # True
" ".isspace()  # True

"123lena".isalnum()  # True
"123lena".isdigit() # False


# Просте форматування рядка
name = 'John'
print('Hello, {}!'.format(name))

# Форматування з декількома аргументами
age = 25
print('Hello, {}. You are {} years old.'.format(name, age))

# Використання іменованих аргументів
print('Hello, {name}. You are {age} years old.'.format(name='Jane', age=30))

# Використання індексів для вказівки порядку аргументів
print('Hello, {1}. You are {0} years old.'.format(age, name))

s = "Hello, World!"
first_five = s[:5]
print(first_five)  # Виведе 'Hello'

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd_numbers = numbers[0:10:2]
odd_numbers = numbers[::2]  # Виведе [1, 3, 5, 7, 9]
print(odd_numbers)  # Виведе [1, 3, 5, 7, 9]

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = numbers[1:10:2]
even_numbers = numbers[1::2]  # Виведе [2, 4, 6, 8, 10]
print(even_numbers)  # Виведе [2, 4, 6, 8, 10]

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
three_numbers = numbers[2:10:3]
print(three_numbers)  # Виведе [3, 6, 9]

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
reverse_numbers = numbers[::-1]
print(reverse_numbers)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
copy_numbers = numbers[:]
print(copy_numbers)


my_list = [1, 2, 3, 4, 5]
my_list.clear()  # Очищає список, видаляючи всі елементи
# my_list.clear().append(6)  # Викличе помилку, оскільки clear() повертає None
my_list.append(6)  # Працює правильно
print(my_list)  # Виведе [6]

my_next_list = [1, 2, 3, 4, 5]  
# print(my_next_list.clear())  # Виведе None, оскільки clear() не повертає значення
my_next_list.clear()  # Очищає список, видаляючи всі елементи
print(my_next_list)  # Виведе [], оскільки список тепер порожній
# print(my_next_list.append(6))  # Виведе None, оскільки append() не повертає значення
my_next_list.append(6)  # Працює правильно
print(my_next_list)  # Виведе [6]

my_new_list = []
print(my_new_list.append(1))  # Виведе None, оскільки append() не повертає значення


sort_topic = [3, 1, 4, 1, 5, 9, 2]
sort_topic.sort()  # Сортує список на місці
print(sort_topic)  # Виведе [1, 1, 2, 3, 4, 5, 9]

sort_chars = ["banana", "apple", "cherry"]
sort_chars.sort()
print(sort_chars)  # Виведе ['apple', 'banana', 'cherry']

a = [3, 1, 2]
a_sorted = a.sort()  # Сортує список на місці, але повертає None
print(a)  # [1, 2, 3]

b = [3, 1, 2]
b_sorted = sorted(b)  # Повертає новий відсортований список
print(b_sorted)  # [1, 2, 3]
print(b)

person = {"name": "Alice", "age": 25, "city": "New York"}
person.pop("age")  # Видаляє ключ "age" і повертає його значення
print(person)  # Виведе {'name': 'Alice', 'city': 'New York'}

person_2 = {"name": "Bob", "age": 30, "city": "Los Angeles"}
age_value = person_2.pop("age")  # Видаляє ключ "age"
print(age_value)  # Виведе 30
print(person_2)  # Виведе {'name': 'Bob', 'city':


my_set = {1, 2, 3}
my_set.add(4)  # Додає елемент 4 до множини
print(my_set)  # Виведе {1, 2, 3, 4}

added_element = my_set.add(5)  # Додає елемент 5 до множини
print(added_element)  # Виведе None, оскільки add() не повертає значення
print(my_set)  # Виведе {1, 2, 3, 4, 5}

my_set.remove(3)  # Видаляє елемент 3 з множини
print(my_set)  # Виведе {1, 2, 4, 5}

removed_element = my_set.remove(2)  # Видаляє елемент 2 з множини
print(removed_element)  # Виведе None, оскільки remove() не повертає значення
print(my_set)  # Виведе {1, 4, 5}