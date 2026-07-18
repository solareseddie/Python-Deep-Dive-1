import decimal
from decimal import Decimal
#help(Decimal)

print(Decimal(10))
print(Decimal(-10))
print(Decimal('10.1'))
print(Decimal('-3.1415'))
t = (1, (3, 1, 4, 1, 5), -4)
print(Decimal(t))
print(Decimal((1, (3, 1, 4, 1, 5), -4)))
print(Decimal((0, (3, 1, 4, 1, 5), -4)))
print(Decimal((1, (3, 1, 4, 1, 5), -3)))
print()

print(format(0.1, '.25f'))
print(Decimal(0.1))
print(Decimal('0.1'))
print(Decimal(0.1) == Decimal('0.1'))
print(Decimal(10) == Decimal('10'))
print()

print(decimal.getcontext())
decimal.getcontext().prec = 2
a = Decimal('0.123456789')
b = Decimal('0.123456789')
print(a, b)
print(0.123456789 + 0.123456789)
print(a + b)
print()

decimal.getcontext().prec = 6
a = Decimal('0.123456789')
b = Decimal('0.123456789')
print(a + b)
with decimal.localcontext() as ctx:
    decimal.getcontext().prec = 2
    c = a + b
    print('c within local context: {0}'.format(c))

print('c within global context: {0}'.format(c))