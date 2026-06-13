# -*- coding: utf-8 -*-

# 1. def double(x): return x * 2
double = lambda x: x * 2
print(f"double(5) = {double(5)}")

# 2. def is_negative(x): return x < 0
is_negative = lambda x: x < 0
print(f"is_negative(-3) = {is_negative(-3)}")

# 3. def add(a, b): return a + b
add = lambda a, b: a + b
print(f"add(3, 7) = {add(3, 7)}")

# 4. def max3(a, b, c): return max(a, b, c)
max3 = lambda a, b, c: max(a, b, c)
print(f"max3(5, 9, 2) = {max3(5, 9, 2)}")

# 5. def get_first(arr): return arr[0] if arr else None
get_first = lambda arr: arr[0] if arr else None
print(f"get_first([1,2,3]) = {get_first([1, 2, 3])}")
print(f"get_first([]) = {get_first([])}")