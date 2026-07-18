a = 10
print(hex(id(a)))
print(type(a))

a += 5
print(hex(id(a)))
print(type(a))

a = 15
print(hex(id(a)))
print(type(a))
print()

a = 10
b = 10
print(hex(id(a)))                   # Points to the same address as b
print(hex(id(b)))                   # Points to the same address as a

