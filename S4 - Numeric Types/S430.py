# int data type: 0, 10, -100, 100000, ..
# Integers represented internally using base-2 binary digits not decimals; (10011)_2 = (19)_10 requires 5 bits to store in base 2
# In 32-bit OS: memory space limited by address numbers -> 32 bits -> 4 GB limit
# Some languages, like Java, provide multiple distinct integer data types using fixed number of bits (byte, short, int, long, ..)
# Python int object uses a variable number of bits; theoretically limited by memory only
# Larger numbers and standard operators (+, *) will get slower and slower

import sys

print(type(100))
print(sys.getsizeof(0))               # overhead of object
print(sys.getsizeof(1))
print(sys.getsizeof(2**1000))
print()

import time


def calc(a):
    for i in range(10000000):
        a * 2


start = time.perf_counter()
calc(10)
end = time.perf_counter()
print(end - start)

start = time.perf_counter()
calc(2**100)
end = time.perf_counter()
print(end - start)

start = time.perf_counter()
calc(2**10000)
end = time.perf_counter()
print(end - start)