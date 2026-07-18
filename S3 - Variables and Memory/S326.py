# The standard version of Python is CPython written in C so most of these issues discussed are specific to this implementation
# Version of Python also affects results; Interning may not apply to our version
# Interning ranges from [-5, 256] and they are singletons; optimization strategy since small integers show up often

a = 10
b = 10
print(id(a))
print(id(b))
print(a is b)

a = -5
b = -5
print(a is b)

a = 257
b = 257
print(a is b)

a = 10
b = int(10)
c = int('10')
d = int('1010', 2)
print(a, b, c, d)
print(id(a), id(b), id(c), id(d))
