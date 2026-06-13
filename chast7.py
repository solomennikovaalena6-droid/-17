# -*- coding: utf-8 -*-
from functools import reduce

# ═══════════════════════════════════════
# ПРОГРАММА: "Анализ успеваемости класса"
# ═══════════════════════════════════════

students = [
    {"name": "Иван", "grades": [4, 5, 3, 4, 5]},
    {"name": "Анна", "grades": [5, 5, 5, 4, 5]},
    {"name": "Петр", "grades": [3, 3, 2, 4, 3]},
    {"name": "Мария", "grades": [4, 4, 4, 5, 4]},
]

# Шаг 1: Отобрать только тех, у кого средний балл >= 4 (filter)
good_students = list(filter(
    lambda s: sum(s["grades"]) / len(s["grades"]) >= 4,
    students
))

# Шаг 2: Преобразовать в формат "Имя: средний_балл" (map)
report = list(map(
    lambda s: f"{s['name']}: {sum(s['grades']) / len(s['grades']):.2f}",
    good_students
))

# Шаг 3: Найти общий средний балл класса (reduce)
all_grades = reduce(lambda a, b: a + b,
                    [sum(s["grades"]) for s in students])
total_count = reduce(lambda a, b: a + b,
                     [len(s["grades"]) for s in students])
class_average = all_grades / total_count

print("Отличники и хорошисты:")
for line in report:
    print(f"  {line}")

print(f"\nСредний балл класса: {class_average:.2f}")