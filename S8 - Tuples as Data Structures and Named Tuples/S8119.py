"""
Tuples as Data Structures
Tuples vs Lists vs Strings

Tuples                      Lists                       Strings
--------------------------------------------------------------------------------
containers                  containers                  containers
order matters               order matters               order matters
heterogenous*/homogenous    heterogenous/homogenous*    homogenous
indexable                   indexable                   indexable
iterable                    iterable                    iterable
immutable                   mutable                     immutable

immutable: fixed length, fixed order, no in-place sort/reversals
mutable: length can change, order of elements can change, can do in-place sort/reversals

Immutability of Tuples
Elements can't be removed
Order of elements can't change
Works well for representing data structures:

- Point: (10, 20)                           \\ 1st element x-coord and 2nd element is y-coord
- Circle: (0, 0, 10)                        \\ 1st element x-coord 2nd element is y-coord and 3rd element is radius
- City: ('London', 'UK', 8_780_000)         \\ 1st element city name 2nd element is country and 3rd element is population

The position of the data has meaning

Think of tuple as data record where the position of the data has meaning

london = ('London', 'UK', 8_780_000)
new_york = ('New York', 'USA', 8_500_000)
beijing = ('Beijing', 'China', 21_000_000)

Because tuples, strings, and integers are immutable we are guaranteed data and data structure for london will never change

Extracting Data from Tuples
Since tuples are sequence types they are indexable

city = london[0]
country = london[1]
population = london[2]

cities = [('London', 'UK', 8_780_000),
          ('New York', 'USA', 8_500_000),
          ('Beijing', 'China', 21_000_000)]

total_population = 0
for city in cities:
    total_population += city[2]

You'll notice how list of cities is homogenous (only contains cities) but cities are heterogenous
We can also use tuple unpacking

new_york = ('New York', 'USA', 8_500_000)       \\ packed three values into tuple
city, country, population = new_york            \\ unpacking tuples

city, country, population = ('New York', 'USA', 8_500_000)
city, country, population = 'New York', 'USA', 8_500_000

Dummy Variables
Likely run across when you look at Python code that uses tuple unpacking
Suppose only interested in city name and population

city, _, population = ('Beijing', 'China', 21_000_000)

_ is a legal variable name so nothing special other than convention that we don't care about

city, ignored, population =  ('Beijing', 'China', 21_000_000)

Also used in extended unpacking

record = ('DJIA', 2018, 1, 19, 25987.35, 26071.72, 25942.83, 26071.72)
symbol, year, month, day, open, high, low, close = record

Let's say only interested in symbol, year, month, day, and close fields

symbol = record[0]
year = record[1]
month = record[2]
day = record[3]
close = record[7]

It looks bad...

symbol, year, close = record[0], record[1], record[7]

This takes elements of a tuple, then packs it into a tuple, and then unpacks the tuple...awful

symbol, year, month, day, *_, close = record

Much cleaner way of doing it
"""