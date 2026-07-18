"""
Categories of Comparison Operators
- binary operators (two items)
- evaluates to a bool value
Identity Operations; is; is not (compares memory address - any type)
Value Comparisons; ==; != (compares values, different types ok but must be compatible)
Ordering Comparisons; < <= > >=; (doesn't work for all types)
Membership Operations: in; not in (iterable types)

Numeric Types
Value comparisons work with all numeric types
Mixed types (except complex) in value and ordering comparisons is supported
Note: Value equality operators work between floats and decimales but equality has some issues (sigfigs)
Ex/ 10.0 == Decimal('10.0') -> True
Ex/ 0.1 = Decimal('0.1') -> False (0.1 not exact as a float)
Ex/ Decimal('0.125') == Fraction(1, 8) -> True

Ordering Comparisons
Work with all numeric types except complex numbers
Ex/ 1 < 3.14 -> True
Ex/ Fraction(22, 7) > math.pi -> True
Ex/ True < Decimal('3.14') -> True
Ex/ Fraction(2, 3) > False -> True

Chained Comparisons
a == b == c -> a == b and b == c (syntax)
a < b < c -> a < b and b < c (syntax)
1 == Decimal('1.0') == Fraction(1, 1) -> True
1 == Decimal('1.5') == Fraction(3, 2) -> False
1 < 2 < 3 -> True
1 < math.pi < Fraction(22, 7) -> True
a < b > c -> a < b and b > c
5 < 6 > 2 -> True
5 < 6 > 10 -> False
a < b < c < d -> a < b and b < c and c < d
1 < 2 < 3 < 4 -> True
1 < 2 > 1 < 2 -> True

if my_min == cnt < val > other <= my_max and not in lst:
    # do something

That works too, not as legible though.
"""

# print(0.1 is (3 + 4j))
# print(3 is 3)
# print([1, 2] is [1, 2])

print('a' in 'This is a test')
print(3 in [1, 2, 3])
print(3 not in [1, 2, 3])

print('key1' in {'key1': 1})
print(1 in {'key1': 1})

print(3 < 5)
# print(1 + 1j < 3 + 4j)

from decimal import Decimal
from fractions import Fraction

print(4 < Decimal('10.5'))
print(Fraction(2, 3) < Decimal('0.5'))
print(4 == 4 + 0j)
print(True == Fraction(2, 2))
print(True < Fraction(3, 2))
print("*" * 80)

print(1 < 2 < 3)
print(1 < 2 and 2 < 3)
print(3 < 2 < 1/0)
print(3 < 2 and 2 < 1/0)
# print(3 < 4 < 1/0)

print(1 < 2 > -5)
print(1 < 2 and 2 > -5)
print(1 < 2 > -5 == Decimal('-5.0'))

import string

print('A' < 'a' < 'z' > 'Z' in string.ascii_letters)

min = 0
max = 100
age = 34
print(min < age < max)
