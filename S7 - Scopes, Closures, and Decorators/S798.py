"""
Scopes and Namespaces
a = 10
Variable that points to some object in memory that contains 10; variable/name is bound to object
Object can be accessed using that name in various parts of the code; can't be accessed just anywhere!
That variable name and its binding only exist in sections of our code; this is the lexical scope/scope of the variable
Bindings are stored in namespaces; each scope has its namespace

The Global Scope
The module scope; spans a single file only; no concept of truly global scope that goes across all modules in Python
Only exception are the built-in globally available objects; e.g. True, False, None, dict, print
The built-in and global variables can be used anywhere inside the module including functions
Global scopes are nested inside the built-in scope

Built-in scope has a namespace
var1 0xA35E
func1 0xFF34A
Module1 Scope has its own namespace
Module2 has its own scope and namespace
Module1 and Module2 don't overlap but live within built-in scope
If you reference a variable name inside a scope and Python does not find it in that scope's namespace then will go into built-in scope
Built-in scope is an enclosing scope of Module1 and Module2

module1.py
print(True)

Python doesn't find print or True in current module/global scope so it looks in enclosing scope -> built-in scope
print and True label exist in the built-in scope

module2.py
print(a)

Python doesn't find a or print in the current/module scope so it looks for them in enclosing built-in scope
Finds print but doesn't find a -> runtime Name Error

module3.py
print = lambda x: 'hello {0}'.format(x)
s = print('world')

Python finds print in the module scope and uses it! s -> hello world!

The Local Scope
When we create functiosn we can create variable names inside functions using assignments; e.g. a = 10
Variables defined inside a function are not created until the function is called
Every time function is called a new scope is created
Variables defined inside function are assigned to that scope -> Functoin Local Scope or Local Scope
Actual object of variable references could be different each time function is called

Ex/
def my_func(a,b):
    c = a * b
    return c

my_func has a, b, c in local scope; no scope or namespace is created at compilation time

my_func('z', 2)

Now Python creates a local scope a -> 'z', b -> 2, c -> 'zz'

my_func(10, 5)

Now Python creates a local scope again a -> 10, b -> 5, c -> 50

Same variable names but in different scopes

Nested Scopes
Scopes are often nested
Built-in Scope > Module Scope > Local Scope
Call the function a 2nd time we have a different local scope

Namespace Lookups
When requesting the object bound to a variable name e.g. print(a)
Python will try to fiund the object bound to the variable; in current local scope first
It will work its way up chain of enclosing scope to find variable

Ex/
Built-in Scope contains True
Module1.py creates a Global Scope
a = 10

def my_func(b):
    print(True)
    print(a)
    print(b)

Python compiles the function, my_func exists in the global scope
b will be local, a will be global, True and print will be built-in

my_func(300)

Calling the function so local scope is created and b -> 300 is bound in local namespace
It will find true in built-in scope, a in global scope, and b in local scope

my_func('a')
Different local scope b -> 'a' in local scope; Same with others

Recall Reference counting
When my_func(var) finishes running the scope is gone too!
The reference count of object var was bound is decrements and var goes out of scope

Accessing the global scope from a local scope
When retrieving global variable from inside function, Python automatically looks in local scope's namespace first then up the chain
local -> global -> built-in
What about modifying global variable from inside the function

a = 0

def my_func():
    a = 100
    print(a)

a -> Python interprets this as a local variable at compile time
Local variable a here masks the global variable a

global: a -> 0, my_func
my_func: a -> 100

We didn't modify the global a

The global Keyword
We can tell Python that variable is meant to be scoped in the global scope by using global keyword

a = 0

def my_func():
    global a
    a = 100

Compiling Global: a -> 0, my_func

my_func()
print(a) -> 100

Global and Local Scoping
When Python encounters a function at compile-time it will scan for any labels/variables that have values assigned to them
if the label has not been specified as global, then it will be local
No namespace has been created
Variables that are referenced but not assigned a value anywhere in the function will not be local and Python will at run time look for them in enclosing

a = 10

def func1():
    print(a)

a is reference only in the entire function at compile time -> a non local

def func2():
    a = 100

assignment, at compile time -> a local

def func3():
    global a
    a = 100

assignment, at compile time -> a global (we told Python to recognize as global)

def func4()
    print(a)
    a = 100

assignment, at compile time -> a local
when we call func4() we get a runtime error for print(a) as it has already decided a is local and not defined yet


"""