# Round function; round(x, n=0) where n is closest multiple of E-n; n can be negative as well; n defaults to return an int (n = 0)
# round(x) -> int; round(x, n) -> same type as x (even if you specify n = 0)
# n = 0 or closest multiple of 10E-0 = 1 or integers; Ex/ round(1.23) -> 1
# n = 1 or closest multiple of 10E-1 = 0.1; Ex/ round(1.23, 1) -> 1.2
# n = -1 or closest multiple of 10E1 = 10; Ex/ round(18.2, -1) -> 20
# Ex/ round(1.25, 1) -> 1.3 rounding up or away from zero
# Ex/ round(-1.25, 1) -> -1.3 rounding down or away from zero
# Ties round away from zero (not up or down in general); Rounding to nearest with ties away from zero
# But in fact: round(1.25, 1) -> 1.2 towards 0 & round(1.35, 1) -> 1.4 away from 0
# NOT standard rounding algorithm we use in every day
# Banker's Rounding: (IEEE 754) Rounds to the nearest value, with ties rounded to the nearest value with an even least significant digit
# round(1.25, 1) -> 1.2 since 1.2 and 1.3 differ between even and odd so choose even
# round(1.35, 1) -> 1.4 since 1.3 and 1.4 differ between odd and even so choose even
# n = -1; round to closest 10
# round(15, -1) -> 20 (10 or 15); round(25, -1) -> 20 (20 or 30)
# Why Banker's Rounding? Less biased with ties away from zero
# With millions of transactions, addition of rounding always increases from zero (bias!)
# Average of 0.5, 1.5, and 2.5 is 1.5
# Standard Rounding 1, 2, 3 average is 2
# Bankers Rounding 0, 2, 2 average is 1.3...
# If you insist on rounding away from zero...
# Common solution is int(x + 0.5); only valid for integers but only works for positive numbers
# Ex/ 10.3 -> int(10.3 + 0.5) = 10; 10.9 -> int(10.9 + 0.5) = 11
# Rounding towards +infinity
# The correct way to do it is sign(x) * int(abs(x) + 0.5); sign(x) = {+1 if x >= 0 or -1 if x <0
# Ex/ 10.5 -> sign(10.5) + int(abs(10.5) + 0.5) -> 11; -10.4 -> sign(-10.5) + int(abs(-10.5) + 0.5) = -11
# Similar formula: int(x + 0.5 * sign(x))
# Can use math.copysign() to get sign
# copysign(x, y) returns magnitude of x with sign of y
# copysign(1, y)


def round_up(x):
    from math import fabs, copysign
    return copysign(1, x) * int(fabs(x) + 0.5)


def round_up(x):
    from math import copysign
    return int(x + copysign(0.5, x))