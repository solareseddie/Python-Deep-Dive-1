# Some strings are automatically interned but don't count on it, and it's all about optimization
# Don't optimize strings unless you're sure you really need it
# Examples here implementing differently than Jupyter

a = 'hello'
b = 'hello'
print(id(a), id(b))
print(a == b)
print(a is b)
print()

a = 'hello world'
b = 'hello world'
print(id(a), id(b))
print(a == b)
print(a is b)
print()

a = '_this_is_a_long_string_used_as_identifier'             # Will be interning because they start with _
b = '_this_is_a_long_string_used_as_identifier'             # associated with identifiers
print(id(a), id(b))
print(a == b)
print(a is b)
print()

import sys

a = sys.intern('hello world')
b = sys.intern('hello world')
c = 'hello world'
print(id(a), id(b), id(c))
print(a == b)
print(a is b)
print(a == c)
print(a is c)
print()


def compare_using_equals(n):
    a = 'a long string that is not interned' * 200
    b = 'a long string that is not interned' * 200
    for i in range(n):
        if a == b:
            pass


def compare_using_interning(n):
    a = sys.intern('a long string that is not interned' * 200)
    b = sys.intern('a long string that is not interned' * 200)
    for i in range(n):
        if a is b:
            pass


import time

start = time.perf_counter()
compare_using_equals(100000000)
end = time.perf_counter()
print('equality', end - start)

start = time.perf_counter()
compare_using_interning(100000000)
end = time.perf_counter()
print('equality', end - start)
