# Some arithmetic operators don't work the same as floats or integers
# // and % also divmod()
# n = d * (n // d) + (n % d) still holds
# for integers // performs floor division  a // b = floor(a/b)
# For Decimals it performs truncated division a // b = trunc(a/b)
# 10 // 3 -> 3; Decimal(10) // Decimal(3) -> Decimal(3)
# -10 // 3 -> -4; Decimal(-10) // Decimal(3) -> Decimal(-3)
# a / b ~ dividend / divisor
# Figure out sign of result;
# use abs for divisor and dividend;
# keep subtracting b from a as long as a >= b
# return signed number of times this was performed
# 10 / 3; res is +; 10 - 3 = 7 - 3 = 4 - 3 = 1 < 3 STOP return 3
# - 10 / 3; res is -; 10 - 3 = 7 - 3 = 4 - 3 = 1 < 3 STOP return 3
# n = -135 d = 4; - 135 // 4 = -34 (INT) = -33 (Decimal)
# -135 % 4 = 1 (INT) = -3 (Decimal)
# Other mathematical operations
# Not all functions in math module found in Decimal class (i.e. trig functions)
# We can use the math module; apply functions from math module to decimals; Decimals will be cast to floats
# decimal.getcontext().prec = 28
# x = 0.01
# x_dec = Decimal('0.01')
# root = math.sqrt(x)
# root_mixed = math.sqrt(x_dec)
# root_dec = x_dec.sqrt()
# print(format(root, '1/27f')) -> 0.100000000005555111123
# print(format(root_mixed, '1.27f')) -> 0.100000000005555111123
# print(root_dec) -> 0.1
# Squaring these back gives different numbers except root_dec