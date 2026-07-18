"""
Non Local Scopes
Inner Functions
Functions within functions

def outer_func():
    # some code

    def inner_func():
        # some code

    inner_func()

outer_func()

Scopes: global > local(outer_func) > local(inner_func)
Nested local scopes; Difference between local scopes and global scopes
Both functions have access to global and built-in as well as respective local scopes
Inner functions has access to enclosing scope - the outer function
That scope is neither local nor global, non-local scopes

Referencing Variables from the Enclosing Space
Ex/
a = 10

def outer_func():
    print(a)

outer_func()
When call outer func Python sees reference to a and looks at global scope since not in local

Ex/
def outer_func():
    a = 10

    def inner_func()
        print(a)

    inner_func()

outer_func()

When we call outer func, inner func is created and called
When inner_func is called, Python doesn't find a in inner_func scope, so it looks in enclosing scope outer_func

Ex/
a = 10

def outer_func():

    def inner_func():
        print(a)

    inner_func()

outer_func()

When we call outer_func, inner_func is defined and called
It cannot find a in local or enclosing so it finds in global

Modifying Global Variables
Ex/
a = 10

def outer_func1():
    global a
    a = 1000

outer_func1()
print(a) -> 1000

def outer_func2():
    def inner_func():
        global a
        a = 'hello'
    inner_func()

outer_func2()
print(a) -> 'hello'

Can do the same with nested functions as before with modifying global variables

Modifying Non-Local Variables
Ex/
def outer_func():
    x = 'hello'

    def inner_func():
        x = 'Python'

    inner_func()
    print(x)

outer_func() -> 'hello'
When inner_func is compiled, Python sees assignment to x in inner_func local but it masks x in outer_scope
Just as with global variables we have to explicitly tell Python we are modifying a nonlocal variable
We do that with nonlocal keyword

def outer_func():
    x = 'hello'

    def inner_func():
        nonlocal x
        x = 'Python'

    inner_func()
    print(x)

outer_func() -> 'Python'

Non-Local Variables
When Python is told that variable is nonlocal, looks in enclosing local scopes until it first encounters it
Will only look in local scopes, not global scope

def outer():
    x = 'hello'

    def inner1():
        def inner2():
            nonlocal x
            x = 'Python'
        inner2()

    inner1()
    print(x)

outer() -> 'Python'

Scope: Global > local(outer) > local(inner1) > local(inner2)

Ex/
def outer():
    x = 'hello'

    def inner1():
        x = 'Python'
        def inner2():
            nonlocal x
            x = 'monty'
        print('inner(before)', x)
        inner2()
        print('inner(after)', x)

    inner1()
    print('outer', x)

outer() -> Python, monty, hello

Ex/
def outer():
    x = 'hello'

    def inner1():
        nonlocal x
        x = 'python'
        def inner2():
            nonlocal x
            x = 'monty'
        print('inner(before)', x)
        inner2()
        print('inner(after)', x)

    inner1()
    print('outer', x)

outer() -> python, monty, monty

Ex/
x = 100
def outer():
    x = 'python'

    def inner1():
        nonlocal x
        x = 'monty'
        def inner2():
            global x
            x = 'hello'
        print('inner(before)', x)
        inner2()
        print('inner(after)', x)

    inner1()
    print('outer', x)

outer() -> monty, monty, monty
print(x) -> hello


"""