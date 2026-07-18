""""
Named Tuples
Interpret tuples as data structures and the position gave it meaning
(10, 20) for (x, y) coordinate

pt = (10, 20)
x, y = pt
x = pt[0]
y = pt[1]

If we wanted tio calculate the distance pt from origin as

dist = math.sqrt((pt[0])**2 + (pt[1])**2)

Not very legible, will have to know that 0, 1 correspond to x, y

Use a Class Instead
Want to make code easier to read for the reader

class Point2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

pt = Point2D(10, 20)
distance = sqrt(pt.x**2 + pt.y**2)

Acceptable, but let's say we have

class Stock:
    def __init__(self, symbol, year, month, day, open, high, low, close):
        self.symbol = symbol
        self.year = year
        self.month = month
        self.day = day
        self.open = open
        self.high = high
        self.low = low
        self.close = close


...too much work.

Class                   Tuple
--------------------------------
djia.symbol             djia[0]
djia.open               djia[4]
djia.close              djia[7]

djia.high - djia.low    djia[5] - djia[6]

Preferable but...

Extra Stuff
At the very least we need to implement the __repr__ method
-> Point(x=10, y=20)
Also implement the __eq__ method
-> Point(10, 20) == Point(10, 20) -> True

class Point2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"

    def __eq__(self, other):
        if isinstance(other, Point2D):
            return self.x == other.x and self.y == other.y
        else:
            return False

Named Tuples to the Rescue
Many reasons to seek another approach, including Point2D objects are mutable!
Drawback is that we have to know what positions mean and if we need to change structure in code - easy to break code

eric = ('Idle', 42)
last_name, age = eric

eric = ('Eric', 'Idle', 42)
last_name, age = eric -> XXXX BROKEN

Class approach:
last_name = eric.last_name
age = eric.age

We want to combine these two approaches using namedtuples
Subclass tuple (inherit from tuples) and add layer to assign property names to positional elements
Located in the collections standard library module

from collections import namedtuple

nametuple is a function which generates a new class -> class factory
- That new class inherits from tuples
- Provides named properties to access elements of the tuple
- Instance of that class is still a tuple

Generating Named Tuple Classes
We have to understand namedtuple is a class factory
When we use it we are creating a new class just as if we had used a class ourselves
namedtuple needs a few things to generate the class
- the class name
- sequence of field names (strings) we want to assign in the order of the elements in the tuple

Field names can be any valid variable name except that they cannot start with an underscore
The return value of the call to namedtuple will be a class
We need to assign that class to variable name in our code so we can use it to construct instances
In general, we use same name as name of the class generated

Point2D = namedtuple('Point2D', ['x', 'y'])

We can create instances of Point2D just as we would with any class

pt = Point2D(10, 20)

The variable name we use to assign class geneated and returned namedtuple is arbitrary

Pt2D = namedtuple('Point2D', ['x', 'y'])
pt = Pt2D(10, 20)

class MyClass:
    pass

Creates an object of type Class with name MyClass at some memory 0xFF3300
Creates a variable MyClass that points to the object

MyClassAlias = MyClass

Variable MyClassAlias also points to MyClass

instance_1 = MyClass()
instance_2 = MyClassAlias()

Both instances are instances of MyClass, instantiate the same class

Similarly,

Pt2DAlias = namedtuple('Point2D', ['x', 'y'])

namedtuple creates Class Point2D and Variable Pt2DAlias points to that class Point2D at memory 0xFF900
This is the same concept as aliasing a function or assigning a lambda function to a variable name

There are many ways we can provide the list of field names to a namedtuple function
- a list of strings
- a tuple of strings (in fact, any sequence)
- a single string with field names separated byu whitespace or commas

namedtuple('Point2D', ['x', 'y'])
namedtuple('Point2D', ('x', 'y'))
namedtuple('Point2D', 'x, y')
namedtuple('Point2D', 'x y')

Instantiating Named Tuples
After we have created a namedtuple class we can instantiate them
The __new__ method of the generated class uses the field names we provided as param names

Point2D = namedtuple('Point2D', 'x y')
pt1 = Point2D(10, 20) -> x=10, y=20
pt2 = Point2D(x=10, y=20) -> x=10, y=20

Accessing Data in a Named Tuple
Since named tuples are regular tuples we can still handle them like other tuples
- by index
- slice
- iterate

Point2D = namedtuple('Point2D', ['x', 'y'])
pt1 = Point2D(10, 20)
isinstance(pt1, tuple) -> True
x, y = pt1
x = pt1[0]
for e in pt1:
    print(e)

We can also access the data using the field names

Point2D = namedtuple('Point2D', ['x', 'y'])
pt1 = Point2D(10, 20)
pt1.x -> 10
pt1.y -> 20

Since namedtuple generated classes inherit from tuple its equivalent to

class Point2D(tuple):
    ...

pt1 is a tuple and therefore immutable

pt1.x = 100 -> ERROR WILL NOT WORK IMMUTABLE

The rename keyword-only argument for namedtuple
Field names for named tuples must be valid identifiers and can't start with underscore

Person = namedtuple('Person', 'name age _ssn') -> ERROR NO UNDERSCORE

namedtuple has a keyword-only argument rename that will automatically rename any invalid field name (defaults to False)
Uses convention: _{position in list of field names}
This will work

Person = namedtuple('Person', 'name age _ssn', rename=True)

And the actual field names would be: name, age, _2

Introspection
We can easily find out the fiel names in a named tuple generated class
class properties -> _fields

Person = namedtuple('Person', 'name age _ssn', rename=True)
Person._fields -> ('name', 'age', '_2')

Remember that namedtuple is a class factory (i.e. generates a class)
We can see what the code was using the class property _source

Point2D = namedtuple('Point2D', ('x', 'y'))
Point2D._source -> (will show the class created and its code)

Extracting Named Tuple Values to a Dictionary
Instance method: _asdict()
That creates a dictionary of all named values in the tuple

Point2D = namedtuple('Point2D', ('x', 'y'))
pt1 = Point2D(10, 20)
pt1._asdict() -> {'x': 10, 'y': 20}
"""