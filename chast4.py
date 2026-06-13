# -*- coding: utf-8 -*-

# 1. Четные, умножить на 10
numbers = [3, 8, 5, 12, 7, 15]
result = list(map(lambda x: x * 10, filter(lambda x: x % 2 == 0, numbers)))
print(f"Четные * 10: {result}")

# 2. Нечетные, возвести в квадрат
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
result = list(map(lambda x: x ** 2, filter(lambda x: x % 2 != 0, numbers)))
print(f"Нечетные в квадрате: {result}")

# 3. Кратные 5, разделить на 5
numbers = [10, 25, 30, 45, 50, 65]
result = list(map(lambda x: x / 5, filter(lambda x: x % 5 == 0, numbers)))
print(f"Кратные 5 / 5: {result}")

# 4. Начинающиеся на гласную, добавить "сладкий "
fruits = ["яблоко", "груша", "арбуз", "дыня"]
vowels = "аеёиоуыэюя"
result = list(map(lambda x: "сладкий " + x, 
                  filter(lambda x: x[0].lower() in vowels, fruits)))
print(f"Сладкие фрукты: {result}")

# 5. Больше 200, уменьшить на 50
numbers = [100, 150, 200, 250, 300]
result = list(map(lambda x: x - 50, filter(lambda x: x > 200, numbers)))
print(f"Больше 200 - 50: {result}")