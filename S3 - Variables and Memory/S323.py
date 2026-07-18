# Shared reference pointing same object in memory
# Python Memory Manager will share references for same definitions for immutable but not for mutable

# a = "hello"
# b = a
#
# print(hex(id(a)))
# print(hex(id(b)))
#
# a = "hello"
# b = "hello"
#
# print(hex(id(a)))
# print(hex(id(b)))
#
# b = "hello world"               # changes memory address of b but not a
#
# print(hex(id(a)))
# print(hex(id(b)))

# a = [1, 2, 3]
# b = a
#
# print(hex(id(a)))
# print(hex(id(b)))
#
# b.append(100)
#
# print(hex(id(a)))
# print(hex(id(b)))
#
# print(a, b)

a = 10
b = 10

print(hex(id(a)))
print(hex(id(b)))

a = 500
b = 500

print(hex(id(a)))
print(hex(id(b)))