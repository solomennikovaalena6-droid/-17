# -*- coding: utf-8 -*-

# 1. Прибавить 10 к каждому числу
numbers = [1, 2, 3, 4, 5]
result = list(map(lambda x: x + 10, numbers))
print(f"Прибавить 10: {result}")

# 2. Возвести в квадрат
numbers = [3, 7, 2, 9, 4]
result = list(map(lambda x: x ** 2, numbers))
print(f"Квадраты: {result}")

# 3. Преобразовать в верхний регистр
letters = ["a", "b", "c"]
result = list(map(lambda x: x.upper(), letters))
print(f"Верхний регистр: {result}")

# 4. Добавить "Студент " перед именем
names = ["Иван", "Анна", "Петр"]
result = list(map(lambda x: "Студент " + x, names))
print(f"Студенты: {result}")

# 5. Разделить на 2
numbers = [10, 20, 30, 40]
result = list(map(lambda x: x / 2, numbers))
print(f"Разделить на 2: {result}")