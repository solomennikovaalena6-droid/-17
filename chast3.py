# -*- coding: utf-8 -*-

# 1. Только числа, кратные 5
numbers = [10, 15, 20, 25, 30]
result = list(filter(lambda x: x % 5 == 0, numbers))
print(f"Кратные 5: {result}")

# 2. Только слова длиннее 3 букв
words = ["кот", "собака", "ёж", "слон"]
result = list(filter(lambda x: len(x) > 3, words))
print(f"Длиннее 3 букв: {result}")

# 3. Только положительные числа
numbers = [-5, 3, -2, 0, 7, -1, 8]
result = list(filter(lambda x: x > 0, numbers))
print(f"Положительные: {result}")

# 4. Только имена на букву "А"
names = ["Анна", "Борис", "Алексей", "Виктор"]
result = list(filter(lambda x: x[0] == "А", names))
print(f"На букву А: {result}")

# 5. Только числа больше 18
numbers = [21, 18, 25, 16, 19, 30]
result = list(filter(lambda x: x > 18, numbers))
print(f"Больше 18: {result}")