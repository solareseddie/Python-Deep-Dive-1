#help(round)

# a = round(1.9)
# print(a, type(a))
# a = round(1.9, 0)
# print(a, type(a))

print("n > 0")
print(round(1.8888, 3))
print(round(1.8888, 2))
print(round(1.8888, 1))
print(round(1.8888, 0))
print()

print("n < 0")
print(round(888.88, 1))
print(round(888.88, 0))
print(round(888.88, -1))
print(round(888.88, -2))
print(round(888.88, -3))
print(round(888.88, -4))
print()

print("Ties // Banker's Rounding")
print(round(1.25, 1))
print(round(1.35, 1))
print(round(-1.25, 1))
print(round(-1.35, 1))
print()

print("Forced Rounding Away from Zero")


def _round(x):
    from math import copysign
    return int(x + 0.5 * copysign(1, x))


print(_round(1.5))
print(_round(-1.5))
print(_round(2.5))
print(_round(-2.5))

