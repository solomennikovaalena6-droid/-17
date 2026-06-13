# -*- coding: utf-8 -*-
from functools import reduce

# 1. Произведение [2, 3, 4, 5]
numbers = [2, 3, 4, 5]
result = reduce(lambda a, b: a * b, numbers)
print(f"Произведение {numbers} = {result}")
# Шаги: 2*3=6, 6*4=24, 24*5=120

# 2. Максимальное [7, 3, 9, 2]
numbers = [7, 3, 9, 2]
result = reduce(lambda a, b: a if a > b else b, numbers)
print(f"Максимум {numbers} = {result}")
# Шаги: max(7,3)=7, max(7,9)=9, max(9,2)=9

# 3. Сумма [10, 20, 30, 40, 50]
numbers = [10, 20, 30, 40, 50]
result = reduce(lambda a, b: a + b, numbers)
print(f"Сумма {numbers} = {result}")
# Шаги: 10+20=30, 30+30=60, 60+40=100, 100+50=150

# 4. Объединить в строку
words = ["Я", "люблю", "Python"]
result = reduce(lambda a, b: a + " " + b, words)
print(f"Строка: '{result}'")
# Шаги: "Я"+" люблю"="Я люблю", "Я люблю"+" Python"="Я люблю Python"

# 5. Наибольший общий делитель
import math
numbers = [5, 10, 15, 20]
result = reduce(lambda a, b: math.gcd(a, b), numbers)
print(f"НОД {numbers} = {result}")

# Дополнительно: Факториал 5
n = 5
factorial = reduce(lambda a, b: a * b, range(1, n + 1))
print(f"Факториал {n} = {factorial}")