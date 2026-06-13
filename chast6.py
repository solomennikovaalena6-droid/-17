# -*- coding: utf-8 -*-
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Задача: четные → квадрат → сумма (должно быть 220)

# ─── Способ 1: Обычный цикл ───
result1 = 0
for x in numbers:
    if x % 2 == 0:
        result1 += x ** 2
print(f"Способ 1 (цикл): {result1}")

# ─── Способ 2: map + filter + reduce ───
result2 = reduce(lambda a, b: a + b,
                 map(lambda x: x ** 2,
                     filter(lambda x: x % 2 == 0, numbers)))
print(f"Способ 2 (map+filter+reduce): {result2}")

# ─── Способ 3: Генератор списка + sum() ───
result3 = sum([x ** 2 for x in numbers if x % 2 == 0])
print(f"Способ 3 (генератор): {result3}")

print("\nОтветы на вопросы:")
print("1. Самый понятный: Генератор списка — читается как обычное предложение")
print("2. Самый короткий: Генератор списка (1 строка)")
print("3. Когда map/filter удобнее: Когда функции уже есть, или цепочка длинная")