# Integers standard arithmetic operations: +, -, *, /, **
# int + int -> int; int - int -> int; int * int -> int; int ** int -> int
# int / int -> float (e.g. 3 / 4 & 10 / 2)
# Rephrasing division: (155 / 4) 155 = 4 * 38 + 3 = (155 // 4) + (155 % 4)
# // is floor division (div), % is modulo operator (mod)
# Always satisfy n = d * (n // d) + ( n % d) (where n = numerator, d = denominator)
# Floor of a real number a is the largest integer <= a; floor(3.14) -> 3, floor(1.999) -> 1, floor(-3.1) -> -4
# a // b = floor(a, b)

print(type(1 + 1))
print(type(2 * 3))
print(type(4 - 10))
print(type(3 ** 6))
print(type(2/3))
print(type(10/2))
print()

import math

print(math.floor(3.14))
print(math.floor(3.999))
print(math.floor(-3.14))
print(math.floor(-3.000005))
print(math.floor(-3.0000000000001))
print(math.floor(-3.0000000000000001))              # This error is due to limited precision of floats
print()

a = 33
b = 16
print(a / b)
print(a // b)
print(math.floor(a / b))
print()

a = -33
b = 16
print(a / b)
print(a // b)
print(math.floor(a / b))
print()

a = -33
b = 16
print(a / b)
print(a // b)
print(math.floor(a / b))
print(math.trunc(a / b))                # truncation is not floor in general
print()

# a = b * (a // b) + (a % b)

a = 13
b = 4
print('{0} / {1} = {2}'.format(a, b, a / b))
print('{0} // {1} = {2}'.format(a, b, a // b))
print('{0} % {1} = {2}'.format(a, b, a % b))
print(a == b * (a // b) + a % b)
print()

a = -13
b = 4
print('{0} / {1} = {2}'.format(a, b, a / b))
print('{0} // {1} = {2}'.format(a, b, a // b))
print('{0} % {1} = {2}'.format(a, b, a % b))
print(a == b * (a // b) + a % b)
print()

a = 13
b = -4
print('{0} / {1} = {2}'.format(a, b, a / b))
print('{0} // {1} = {2}'.format(a, b, a // b))
print('{0} % {1} = {2}'.format(a, b, a % b))
print(a == b * (a // b) + a % b)
print()

a = -13
b = -4
print('{0} / {1} = {2}'.format(a, b, a / b))
print('{0} // {1} = {2}'.format(a, b, a // b))
print('{0} % {1} = {2}'.format(a, b, a % b))
print(a == b * (a // b) + a % b)
print()