a = 10


def my_func(n):
    c = n ** 2
    return c


def my_func(n):
    print('global a:', a)
    c = a ** n
    return c


print(my_func(2))


def my_func(n):
    a = 20
    c = a ** n
    return c


print(a)
print(my_func(2))
print(a)


def my_func(n):
    global a
    a = 20
    c = a ** n
    return c


print(a)
my_func(2)
print(a)


def my_func():
    global var
    var = 'hello world'
    return


# print(var)
print(my_func())
print(var)

a = 10


def my_func():
    global a
    a = 'hello'
    print('global a:', a)


my_func()

a = 10

def my_func():
    print('global a:', a)
    a = 'hello world'
    print(a)


# my_func()

f = lambda n: print(a**n)
f(2)

print(True)


def print(x):
    return 'hello {0}'.format(x)


# print('world', "!")
del print

print('world')

for i in range(10):
    x = 2 * i

print(x)