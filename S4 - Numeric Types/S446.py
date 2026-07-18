# Constructing Decimal Objects: Decimal class in decimal module (e.g. import decimal // from decimal import Decimal) // decimal.Decimal (can use this)
# Decimal(x); x can be a variety of types (ex/ integers, other Decimal objects, strings, tuples, floats)
# Integers: a = Decimal(10); Strings: a = Decimal('0.1'); Tuples: a = Decimal((1, (3, 1, 4, 1, 5), -4)) -> -3.145
# Don't use float as it saves every decimal point
# Tuples Constructor
# 1.23 -> +123 x 10E-2; -1.123 -> -123E-2 (sign, digits, exponent)
# (s, (d1, d2, ...), exp) where s(x) = 0 if x >= 0 or 1 if x < 0
# - 3.1415 = (1, (3, 1, 4, 1, 5), -4); a = Decimal((1, (3, 1, 4, 1, 5), -4)) -> -3.1415
# Context Precision and the Constructor
# Affects mathematical operations not the constructor
# decimal.getcontext().prec = 2
# a = Decimal('0.12345') a -> 0.12345
# b = Decimal('0.12345') b -> 0.12345
# c = a + b -> 0.25 (Because context only affects operations not constructors)
# Local vs Global Contexts
# decimal.getcontext().prec = 6
# a = Decimal('0.12345') a -> 0.12345
# b = Decimal('0.12345') b -> 0.12345
# print(a + b) -> 0.24690
# with decimal.localcontext() as ctx:
#   ctx.prec = 2
#   c = a + b -> 0.25
# print(c) -> 0.25