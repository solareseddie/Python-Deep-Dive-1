# Everything is an object, including data types, functions, classes, etc..
# They all have memory addresses (e.g. def my_func() has an id you can get id(my_func))
# Any object can be assigned to a variable, any object can be passed to a function, any object can be returned from a function
# Warning: my_func is the name of the function, my_func() will invoke the function

a = 10
print(type(a))
b = int(10)             # Instantiate of class int
print(type(b))

# help(int)

c = int()
print(c)
c = int('101', base=2)
print(c)
print()

def square(a):
    return a ** 2


print(type(square))
f = square
print(id(square))
print(id(f))
print(f is square)
print(square(2))
print(f(2))
print()


def cube(a):
    return a ** 3


def select_function(fn_id):
    if fn_id == 1:
        return square
    else:
        return cube


f = select_function(1)
print(f is square)
print(f(2))
f = select_function(2)
print(f is cube)
print(f(2))
print(select_function(2)(3))
print()


def exec_function(fn, n):
    return fn(n)


print(exec_function(cube, 3))
print(exec_function(square, 3))