"""
Named Tuples - DocStrings and Default Values
Default Docs for Named Tuples
When we create a named tuple class, default docstrings are created

Point2D = namedtuple("Point2D", ["x", "y"])
point2D.__doc__         -> Point2D(x,y)
Point2D.x.__doc__       -> Alias for field 0
Point2D.y.__doc__       -> Alias for field 1

help(Point2D)

->
classPoint2D(builtins.tuple)
    Point2D
    x
        Alias for field 0
    y
        Alias for field 1

Overriding DocStrings
We can override docstrings by specifying values for __doc__properties (not unique to namedtuples)

Point2D.__doc__ = 'Represents a 2D Cartesian coordinate.'
Point2D.x.__doc__ = 'x coordinate'
Point2D.y.__doc__ = 'y coordinate'

help(Point2D)
classPoint2D(builtins.tuple)
    Represents a 2D Cartesian coordinate.
    x
        x coordinate
    y
        y coordinate

Default Values
The namedtuple function does not provide us a way to define default values for each field
Two approaches:

Using a prototype:
Create an instance of the named tuple with default values - the prototype
Create any additional instances of the named tuple using the prototype._replace method
You will need a supply of default for every field (which can be None)

Using the __defaults__ property:
Directly set the defaults of the named tuple constructor (the __new__ method)
You do not need to specify a default for every field

Remember that you cannot have a non-defaulted parameter after the defaulted parameter

def func(a, b=10, c=20) GOOD
def func(a, b=10, c) BAD NEED DEFAULT FOR EVERY AFTER FIRST

Using a Prototype

Vector2D = namedtuple("Vector2D", 'x1 y1 x2 y2 origin_x origin_y')
vector_zero = Vector2D(x1=0, y1=0, x2=0, y2=0, origin_x=0, origin_y=0)
or
vector_zero = Vector2D(0, 0, 0, 0, 0, 0) -> Vector2D(x1=0, y1=0, x2=0, y2=0, origin_x=0, origin_y=0)

To construct a new instance of Vector2D we now use vector_zero._replace

v1 = vector_zero._replace(x1=10, y1=10, x2=20, y2=20) -> Vector2D(x1=10, y1=10, x2=20, y2=20, origin_x=0, origin_y=0)

Using __defaults__

def fun(a, b=10, c=20):
    pass

func.__defaults__ -> (10, 20)

a   b   c           (RIGHT ALIGNED)
    10  20

The __defaults__ property is writable, so we can set it to a tuple of our choice
Just don't provide more defaults than parameters - extras will be ignored

We need to provide defaults to the constructor of our named tuple class __new__

Vector2D = namedtuple("Vector2D", 'x1 y1 x2 y2 origin_x origin_y')
Vector2D.__new__.__defaults__ = (0, 0)

x1  y1  x2  y2  origin_x  origin_y
                0         0

v1 = Vector2D(10, 10, 20, 20)
v1 -> Vector2D(x1=10, y1=10, x2=20, y2=20, origin_x=0, origin_y=0)

Cleaner than the prototype approach
"""