# Drawbacks for Decimal class vs float class
# Not as easy to code; be more careful; tedious
# Not all math functions in math modules exist (i.e. trig functions); Mod & Div operators don't work the same as floats
# More memory overhead & much slower than floats (relatively)

from decimal import Decimal
import sys
import time
import math

a = 3.1415
b = Decimal('3.1415')
print(sys.getsizeof(a))
print(sys.getsizeof(b))


def run_float(n=1):
    for i in range(n):
        a = 3.1415


def run_decimal(n=1):
    for i in range(n):
        a = Decimal('3.1415')


n = 10000000
start = time.perf_counter()
run_float(n)
end = time.perf_counter()
print('float: ', end - start)

start = time.perf_counter()
run_decimal(n)
end = time.perf_counter()
print('decimal: ', end - start)


def run_float(n=1):
    a = 3.1415
    for i in range(n):
        a + a

def run_decimal(n=1):
    a = Decimal('3.1415')
    for i in range(n):
        a + a


start = time.perf_counter()
run_float(n)
end = time.perf_counter()
print('float: ', end - start)

start = time.perf_counter()
run_decimal(n)
end = time.perf_counter()
print('decimal: ', end - start)

n = 5000000

def run_float(n=1):
    a = 3.1415
    for i in range(n):
        math.sqrt(a)

def run_decimal(n=1):
    a = Decimal('3.1415')
    for i in range(n):
        a.sqrt()


start = time.perf_counter()
run_float(n)
end = time.perf_counter()
print('float: ', end - start)

start = time.perf_counter()
run_decimal(n)
end = time.perf_counter()
print('decimal: ', end - start)