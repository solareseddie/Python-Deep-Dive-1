"""
Callables
Any object that can be called using () operator; always return a value
Functions & Methods; many more objects that are callable
Can use built-in function called callable to see if object is callable
callable(print) -> True
callable('abc'.upper) -> True
callable(str.upper) -> True
callable(callable) -> True
callable(10) -> False

Different Types of Callables
Built-in functions; print, len, callable
Built-in methods; a_str.upper, a_list.append
User-Defined Functions; created using def or lambda expressions
Methods; functions bound to an object
Classes; MyClass(x, y, z) -> __new__(x, y, z) -> creates new object -> __init__(self, x, y, z) -> returns the object (reference)
Class Instances; if the class implements __call__ method
Generators/Coroutines/Asynchronous Generators
"""

print(callable(print))
print()
print('hello')
result = print('hello')
print(result)

l = [1, 2, 3]
print(callable(l.append))
result = l.append(4)
print(l)
print(result)

s = 'abc'
print(callable(s.upper))
result = s.upper()
print(result)

from decimal import Decimal

print(callable(Decimal))
a = Decimal('10.5')
print(a)
print(type(a))
print(callable(a))


class MyClass:
    def __init__(self, x=0):
        print('initializing...')
        self.counter = x


print(callable(MyClass))
a = MyClass(100)
print(a.counter)
print(callable(a))


class MyClass:
    def __init__(self, x=0):
        print('initializing...')
        self.counter = x

    def __call__(self, x=1):
        print('updating counter...')
        self.counter += x


b = MyClass()
MyClass.__call__(b, 10)
print(b.counter)
print(callable(b))
b()
print(b.counter)
b(100)
print(b.counter)
print(type(MyClass))
print(type(Decimal))