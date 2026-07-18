print("a")
# help(print)
# print(value="a")


def my_func(a, b):
    return a + b


print(my_func(1, 2))
print(my_func(b=2, a=1))


def my_func(a, b, *, c):
    return a + b + c


print(my_func(1, 2, c=3))


def my_func(a, b, /):
    return a + b


print(my_func(1,2))
# print(my_func(a=1, b=2))


def my_func(a, b, /, *, c):
    return a + b + c


# print(my_func(1, 2, 3))
print(my_func(1, 2, c=3))

print("*" * 120)

a, b = "hello", "world"
print(f"a={a}, b={b}")
print(f"{a=}, {b=}")
print(f"{a=:s}, {b=:s}")

from datetime import datetime
from math import pi

d = datetime.utcnow()
e = pi

print(f"{d=}, {e=}")
print(f"{d=:%Y-%m-%d %H:%M:%S}, {e=:.3f}")

sentence = ["Python", "rocks!"]
print(f"{1 + 2 = }, {' '.join(sentence)=}")

print("*" * 120)

a = 100.5
print(a.as_integer_ratio())

from fractions import Fraction

f = Fraction(1, 2)
print(f)
print(f.as_integer_ratio())

a = 12
print(a.as_integer_ratio())

flag = False
print(flag.as_integer_ratio())

print("*" * 120)

from functools import lru_cache


@lru_cache(maxsize=3)
def fib(n):
    if n <= 2:
        return 1
    else:
        return fib(n - 1) + fib(n - 2)


print(fib(100))


@lru_cache()
def fib(n):
    if n <= 2:
        return 1
    else:
        return fib(n - 1) + fib(n - 2)


print(fib(100))


@lru_cache
def fib(n):
    if n <= 2:
        return 1
    else:
        return fib(n - 1) + fib(n - 2)


print(fib(100))

print("*" * 120)

import math

a = (0, 0)
b = (1, 1)

dist = math.sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)
print(dist)


print(math.dist(a, b))

print("*" * 120)

from collections import namedtuple

NT = namedtuple('NT', "a b c", defaults=(10, 20, 30))
nt = NT()
print(nt)

NT = namedtuple('NT', "a b c", defaults=(20, 30))

nt = NT(10)
print(nt)

NT = namedtuple("NT", 'a b c d e f', defaults=("xyz",) * 6)

nt = NT()
print(nt)

nt = NT(c = 100)
print(nt)

NT = namedtuple("NT", 'a b c', defaults=([],) * 3)

nt = NT()
print(nt)
nt.a.append(100)
print(nt)

NT = namedtuple("NT", 'a b c', defaults=(10, 20, 30))

nt = NT()
print(nt)
print(NT._field_defaults)

NT = namedtuple("NT", 'a b c', defaults=(20, 30))
print(NT._field_defaults)

print(nt._asdict())

print("*" * 120)

d = {'a': 1, 'b': 2}
print(list(d.keys()))
print(list(reversed(d.keys())))
print(list(reversed(d.values())))
print(list(reversed(d.items())))

a = 10
b = 10
print(a is b)

a = 10_000
b = 10_000

print(a is b)
print(a is 1)

a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)
print(a is b)