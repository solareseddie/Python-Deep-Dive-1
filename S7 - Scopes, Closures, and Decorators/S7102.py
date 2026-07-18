"""
Closures
Free Variables and Closures
Remember: Functions defined inside another function can access the outer (nonlocal) variables

def outer():
    x = 'python'

    def inner():
        print("{0} rocks!".format(x))      <- x refers to one in outer's scope; nonlocal variable x is free variable

    inner()

outer() -> python rocks!

When we consider inner, we are looking at:
- the function inner
- the free variable x (with current value python)
This is called a closure

Returning the inner function

def outer():
    x = 'python'

    def inner():
        print("{0} rocks!".format(x))

    return inner

x is a free variable in inner, it is bound to variable x in outer this happens when outer runs; this is closure
When we return inner we are returning the closure
We can assign that return value to a variable name

fn = outer()
fn() -> python rocks!

When we called fn at that time Python determined the value of x in the extended scope
But notice that outer had finished running before we called fn - it's scope was "gone"

Python Cells and Multi-Scoped Variables

def outer():
    x = 'python'
    def inner():
        print(x)
    return inner

Here the value of x is common between two scopes:
- outer
- closure
The label x is in two different scopes but always references the same value
Python does this by creating a cell as an intermediary object

outer.x -> CELL: 0xA500 (Memory); 0xFF100 (Reference) -> STR: 0xFF100 (Memory); python
inner.x -> CELL: 0xA500 (Memory); 0xFF100 (Reference) -> STR: 0xFF100 (Memory); python

indirect reference
In effect, both variables x (in outer and inner), point to the same cell
When requesting the value of the variable, Python will double-hop to get the final value

Closures
You can think of the closure as a function plus an extended scope that contains free variables
The free variable's value is the object that the cell points to - could change over time
Every time the function in the closure is called and the free variable is referenced,
Python looks uyp the cell opbject and then whatever the cell is pointing to

def outer():
    a = 100
    ------------------------------------CLOSURE
    x = 'python'

    def inner():
        a = 10 # local
        print("{0} rocks!".format(x))
    ------------------------------------CLOSURE
    return inner

The closure points to the cell which indirectly references string python
a is not part of the closure

fn = outer()
fn -> inner + extended scope x

Introspection

def outer():
    a = 100
    x = 'python'
    def inner():
        a = 10
        print("{0} rocks!".format(x))
    return inner

fn = outer()

fn.__code__.co_freevars -> ('x', )
fn.__closure__ -> (<cell at 0xA500: str object at 0xFF100>,)

def outer():
    x = 'python'
    print(hex(id(x)) ------------------------> 0xFF100 indirect reference to string
    def inner():
        print(hex(id(x)) --------------------> 0xFF100 indirect reference to string
        print("{0} rocks!".format(x))
    return inner

fn = outer()
fn()

Modifying Free Variables

def counter():
    count = 0

    def inc():
        nonlocal count
        count += 1
        return count

    return inc

count is a free variable and it is bound to the cell count

fn = counter()

fn -> inc + count -> 0

fn() -> 1

count's indirect reference changed from the object 0 to the object 1

fn() -> 2

Multiple Instances of Closures
Every time we run a function, a new scope is created
If that function generates a closure, a new closure is created every time as well

def counter():
    count = 0

    def inc():
        nonlocal count
        count += 1
        return count

    return inc

f1 = counter()
f2 = counter()
Two different closures with no same scope
Cells are different for both, but the value it points to is the same

f1() -> 1
f1() -> 2
f1() -> 3

f2() -> 1

f1 and f2 do not have the same extended scope; they are different instances of the closures; the cells are different

Shared Extended Scopes

def outer():
    counter = 0

    def inc1():
        nonlocal count
        count += 1
        return count

    def inc2():
        nonlocal count
        count += 1
        return count

    return inc1, inc2

count is a free variable bound to count in the extended scope; count is common between the two counts

f1, f2 = outer()

f1() -> 1
f2() -> 2

You may think this common extended scope is highly unusual, but it's not! (Happens by mistake)

def adder(n):
    def inner(x):
        return x + n

    return inner

add_1 = adder(1)
add_2 = adder(2)
add_3 = adder(3)

Three different closures with no common scopes

add_1(10) -> 11
add_2(10) -> 12
add_3(10) -> 13

But suppose we tried it this way

adders = []
for n in range(1, 4):
    adders.append(lambda x: x + n)

n is a free variable and we created a closure
lambda expression creates functions not closures

n = 1: free variable is n and bound to n we created in loop
n = 2: free variable is n and bound to n we created in loop (same n)
n = 3: free variable is n and bound to n we created in loop (same n)

Now we can call the adders in the following way

adders[0](10) -> 10
adders[1](10) -> 10
adders[2](10) -> 10

n is evaluated when closure is called

Nested Closures

def incrementer(n):
    def inner(start):
        current = start
        def inc():
            nonlocal current
            current += n
            return current

        return inc
    return inner

(inner)
fn = incrementer(2) -> fn.__code__.co_freevars -> 'n' n = 2
(inc)
inc_2 = fn(100) -> inc_2.__code__.co_freevars -> 'current', 'n'; current = 100, n = 2
(calls inc)
inc_2() -> 102 (current = 102, n = 2)
inc_2() -> 104 (current = 104, n = 2)

"""

