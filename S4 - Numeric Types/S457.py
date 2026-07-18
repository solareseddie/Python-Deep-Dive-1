# not --> and --> or precedence
print(True or True and False)
print(True or (True and False))
print((True or True) and False)

# Short-Circuiting
print(True or Y)
print(False and Y)

a = 10
b = None

# if a / b > 2:
#     print('a is at least twice b')

if b and a / b > 2:
    print('a is at least twice b')

import string
#help(string)

a = 'c'
print(a in string.ascii_uppercase)
print(string.ascii_uppercase)
print(string.digits)
print(string.ascii_letters)

name = None
if name and name[0] in string.digits:
    print("Name cannot start with a digit")

name = ''
print(bool(name))
