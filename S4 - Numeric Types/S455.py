print(bool(1))
print(bool(0))
print(bool(-1))
print(bool(100))

# bool(x) looks for __bool__ method to run or __len__ if not found
# help(int)

print(100 != 0)
print(bool(100))
print(bool(0), 0 != 0)
print(bool(100), (100).__bool__())
print(bool(0), (0).__bool__())

# help(list)

a = []
print(bool(a))
print(bool(a.__len__()))

print(bool(0.0), bool(0+0j))

from decimal import Decimal
from fractions import Fraction

print(bool(Fraction(0, 1)), bool(Decimal('0.0')))
print(bool(10.5), bool(1j), bool(Fraction(1, 2)), bool(Decimal('10.5')))

a = [1, 2]
b = 'abc'
c = (1, 2)

print(bool(a), bool(b), bool(c))

a = {'a': 1}
b = {1, 2}
print(a, b)
print(bool(a), bool(b))

print(bool(None))

a = [1, 2, 3]

if a is not None and len(a) > 0:
    print(a[0])
else:
    print('Nothing to see here')

if a:
    print(a[0])
else:
    print('Nothing to see here')

a = None

# Careful writing it this way - order matters
# if len(a) > 0 and a is not None:
#     print(a[0])
# else:
#     print('Nothing to see here')