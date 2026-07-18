import sys
import ctypes


def ref_count(address: int):
    return ctypes.c_long.from_address(address).value


a = [1, 2, 3]

print(id(a))
print(sys.getrefcount(a))           # creates a secondary reference resulting in 2
print(ref_count(id(a)))             # does not create a secondary reference because ID finishes running and releases pointer to address
print()

b = a

print(id(b))
print(ref_count(id(a)))
print()

c = a

print(ref_count(id(a)))
print()

c = 10

print(ref_count(id(a)))
print()

b = None

print(id(b))
print(ref_count(id(a)))
print()

a_id = id(a)
a = None
print(ref_count(id(a)))            # when last reference is dropped, Memory Manager frees up address and is now available
print()