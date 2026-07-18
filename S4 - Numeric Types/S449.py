import decimal
from decimal import Decimal

# // and % operators for integers and decimals
# always satisfies n = d * (n // d) + (n % d) where n / d

x = 10
y = 3
print(x // y, x % y)
print(divmod(x, y))
print(x == y * (x // y) + (x % y))
print()

x = Decimal(10)
y = Decimal(3)
print(x // y, x % y)
print(divmod(x, y))
print(x == y * (x // y) + (x % y))
print()

x = - 10
y = 3
print(x // y, x % y)
print(divmod(x, y))
print(x == y * (x // y) + (x % y))
print()

x = Decimal(-10)
y = Decimal(3)
print(x // y, x % y)
print(divmod(x, y))
print(x == y * (x // y) + (x % y))
print()

# Other math functions
# help(Decimal)
# Does not have trig functions in Decimal class

a = Decimal('0.1')
print(a.ln())
print(a.exp())
print(a.sqrt())

import math

print(math.log(a))
print(math.exp(a))
print(math.sqrt(a))
print()

x = 0.01
x_dec = Decimal('0.01')
root_float = math.sqrt(x)
root_mixed = math.sqrt(x_dec)
root_dec = x_dec.sqrt()
print(format(root_float, '1.27f'))
print(format(root_mixed, '1.27f'))
print(format(root_dec, '1.27f'))
print()

print(format(root_float * root_float, '1.27f'))
print(format(root_mixed * root_mixed, '1.27f'))
print(format(root_dec * root_dec, '1.27f'))
