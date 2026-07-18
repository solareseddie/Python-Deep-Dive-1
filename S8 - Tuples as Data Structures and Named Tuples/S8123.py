"""
Named Tuples - Modifying and Extending
Named Tuples are Immutable
Just like with strings we have to create a new tuple with modified values

Point2D = namedtuple('Point2D', 'x y')
pt = Point2D(0, 0)

Suppose we need to change the x-coordinate
Simple Approach

pt = Point2D(100, pt.y)

Note that the memory address of pt has now changed

Drawback
This can work well but has a drawback

Stock = namedtuple('Stock', 'symbol year month day open high low close')
djia = Stock('DJIA', 2018, 1, 25, 26_313, 26_458, 26_260, 26_393)

Suppose we want to change the close field

djia = Stock(djia.symbol,
             djia.year,
             djia.month,
             djia.day,
             djia.open,
             djia.high,
             djia.low,
             djia.close)

painful..

Maybe slicing or unpacking?

current = djia[:7] -> ('DJIA', 2018, 1, 25, 26_313, 26_458, 26_260) // tuple
*current, _ = djia -> ['DJIA', 2018, 1, 25, 26_313, 26_458, 26_260] // list

djia = Stock(*current, 26_394)

We can also use the _make class method - but we need to create an iterable that contains all the values first

new_values = current + (26_394,) \\ for tuples
new_values = current.append(26_394) \\ for lists

new_values -> 'DJIA', 2018, 1, 25, 26_313, 26_458, 26_260, 26_394

djia = Stock._make(new_values)

new_values must be an iterable
This still has drawbacks

djia = Stock('DJIA', 2018, 1, 25, 26_313, 26_458, 26_260, 26_393)

What if we want to change the value of value say day?

*pre, day, *post = djia XXX NOT VALID
pre = djia[:3]
post = djia[4:]

new_values = pre + (26, ) + post
djia = Stock(*new_values)

But this still has some drawbacks...
What if we want to modify index 3 and index 5..

new_values = djia[:3] + (26, ) + djia[4:5] + (26_459, ) + djia[6:]
djia = Stock(*new_values)

The _replace instance method
It will copy the named tuple into a new one, replacing any values from keyword arguments
They keyword arguments are simply the field names in the tuple and the new value
The keyword name must match an existing field name

Stock = namedtuple('Stock', 'symbol year month day open high low close')
djia = Stock('DJIA', 2018, 1, 25, 26_313, 26_458, 26_260, 26_393)

djia = djia._replace(day=26, high=26_459, close=26_394)
djia -> 'DJIA', 2018, 1, 26, 26_313, 26_459, 26_260, 26_394

Extending a Named Tuple
Sometimes we want to create a named tuple that extends another named tuple, appending one or more fields

Stock = namedtuple('Stock', 'symbol year month day open high low close')

We want to create a new named tuple class, StockExt that adds a single field previous_close
When dealing with classes this is done by using subclassing but not easy to do with namedtuples

Point2D = namedtuple('Point2D', 'x y')

Now we want to create a Point3D tuple with an extra parameter; obvious approach

Point3D = namedtuple('Point3D', 'x y z')

But what happens if you have a lot of fields? Code is not clean

Stock = namedtuple('Stock', 'symbol year month day open high low close')
StockExt = namedtuple('Stock', 'symbol year month day open high low close previous_close')

How about re-using Stock?

Stock = namedtuple('Stock', 'symbol year month day open high low close')
Stock._fields -> 'symbol', 'year', 'month', 'day', 'open', 'high', 'low', 'close'

We can then create a new named tuple by extending the _fields tuple

new_fields = Stock._fields + ('previous_close',)
StockExt = namedtuple('StockExt', new_fields)

We can also use an existing instance to create a new StockExt instance with same common values adding in our previous_close

Stock = namedtuple('Stock', 'symbol year month day open high low close')
StockExt = namedtuple('StockExt', Stock._fields + ('previous_close',))
djia = Stock('DJIA', 2018, 1, 25, 26_313, 26_458, 26_260, 26_393)
djia_ext = StockExt(*djia, 26_000)

or

djia_ext = StockExt._make(djia + (26_000, ))

"""