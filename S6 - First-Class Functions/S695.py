"""
The operator Module
Functional equivalents to Operators

l = [2, 3, 4]
reduce(lambda a, b: a * b, l)

We can use lambda expression to create a functional version of the * operator
Happens often, so operator module was created; convenience module

Arithmetic Functions
add(a, b)
mul(a, b)
pow(a, b)
mod(a, b)
floordiv(a, b)
neg(a)
...and more

Comparison and Boolean Operators
lt(a, b)
le(a, b)
gt(a, b)
ge(a, b)
eq(a, b)
ne(a, b)
is_(a, b)
is_not(a, b)
and_(a, b)
or_(a, b)
not_(a, b)

Sequence/Mapping Operators
concat(s1, s2)
contains(s, val)
countOf(s, val)
getitem(s, i)       //variants that use slices
setitem(s, i, val)  //mutable only; variants that use slices
delitem(s, i)       //mutable only; variants that use slices

Item Getters
The itemgetter function returns a callable
getitem(s, i); 2 params and returns s[i]
s = [1, 2, 3]
getitem(s, 1) -> 2
itemgetter(i) returns a callable which takes single param as sequence object
f = itemgetter(1)
s = [1, 2, 3]
f(s) = 2
s = 'python'
f(s) = 'y'
We can pass more than one index to itemgetter
l = [1, 2, 3, 4, 5, 6]
s = 'python'
f = itemgetter(1, 3, 4)
f(l) -> (2, 4, 5)
f(s) -> ('y', 'h', 'o')

Attribute Getters
The attrgetter function similar to itemgetter but used to retrive object attributes; returns callable
Suppose my_obj is object with three properties
my_obj.a -> 10
my_obj.b -> 20
my_obj.c -> 30
f = attrgetter('a')
f(my_obj) -> 10
f = attrgetter('a', 'c')
f(my_obj) -> (10, 30)
Can also call directly
attrgetter('a', 'b', 'c')(my_obj) -> (10, 20, 30)

Calling another Callable
Consider str class providing upper() method
s = 'python'
s.upper() -> 'PYTHON'
f = attrgetter('upper')
f(s) -> (upper method of s), it is callable and can be used using ()
f(s)() -> 'PYTHON'
attrgetter('upper')(s)() -> 'PYTHON'
Or we can use slightly simpler methodcaller function
methodcaller('upper')('python') -> 'PYTHON'
Basically methodcaller retrieves named attribute and calls it as well
Can handle more arguments as well
"""