# Compare memory address by using operator "is" (e.g. var_1 is var_2); Negate using "is not"
# Compare internal state of object use equality operator "==" (e.g. var_1 == var_2); Negate using "!="
# None object assigned to variables not set; real object and memory manager will use common reference to None

a = 10
b = 10
print(id(a))
print(id(b))
print("a is b", a is b)
print("a == b", a == b)
print()

a = 500
b = 500.0
print(id(a))
print(id(b))
print("a is b", a is b)
print("a == b", a == b)
print()

a = [1, 2, 3]
b = [1, 2, 3]
print(id(a))
print(id(b))
print("a is b", a is b)
print("a == b", a == b)
print()

a = 10
b = 10.0
print(id(a))
print(id(b))
print("a is b", a is b)
print("a == b", a == b)
print()

a = 10 + 0j
print(type(a))
print(type(b))
print("a is b", a is b)
print("a == b", a == b)
print()

print(id(None))
print(type(None))
a = None
b = None
c = None
print(a is b)
print(a is c)
print(a is None)
print(b is None)
print(c is None)