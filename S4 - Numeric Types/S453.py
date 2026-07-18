"""
Booleans
bool class (PEP 285); subclass of int class; all properties and methods of integers
print(issubclass(bool, int)) -> True
Two constants defined: True and False
print(isinstance(True, bool)) -> True
print(isinstance(True, int)) -> True
Singleton objects; True points to bool address with value of 1; False points to bool address with value of 0
is vs ==
is compares memory addresses; == checks equality of variable of address
For boolean expressions == and is are equivalent since they are singleton objects
a == True; a is True where a is bool
But since bool are also int, they can be interpreted as 1 and 0
int(True) -> 1; int(False) -> 0
BUT: True and 1 are not the same objects; true and 1 live in different addresses and not the same type
id(True) != id(1)
Same with False and 0
True is 1 -> False; True == 1 -> True
Booleans as Integers
This can lead to strange behavior (polymorphism)
True > False -> True; (1 == 2) == False -> True; (1 == 2) == 0 -> True
Any integer operation will also work with boolean
True + True + True -> 3; (True + True + True) % 2 -> 1
The Boolean Constructor
bool(x) returns True when x is True and False when x is False
Every class implements its truth value; truth value "truthyness" of an object
Integers have a truth value: bool(0) -> False (0 is falsy); bool(x) -> True for any int !=0
"""

#help(bool)
print(issubclass(bool, int))
print(type(True), id(True), int(True))
print(type(False), id(False), int(False))

print(3 < 4)
print(type(3 < 4))
print(id(3 < 4))
print((3 < 4) == True)
print((3 < 4) is True)
print(None is False)

print((1 == 2) == False)
print((1 == 2) is False)
#print(1 == 2 == False)
# 1 == 2 and 2 == False

print(int(True), int(False))
print(1 + True)
print(100 + False)
print(True > False)
print((True + True + True) % 2)
print(-True)
print(True and False)
print(True or False)

print(bool(0))
print(bool(1))
print(int(True))
print(int(False))
print(bool(100))
print(bool(-1))
print(bool(0))