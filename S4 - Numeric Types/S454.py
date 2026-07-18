"""
All objects have an associated Truth Value
Every object has a True truth value, except:
- None
- False
- 0 in any numeric type (0, 0.0, 0+0j, ...)
- empty sequences (e.g. list, tuple, strings, ...)
- empty mapping types (e.g. dictionary, set, ...)
- custom classes that implement a __bool__ or __len__ method that returns False or 0
Under the Hood
Classes define truth values by defining special instance method:
__bool__(self) or __len__(self)
Then if we call bool(x) Python executes x.__bool__() or x.__len__() if __bool__ not defined
If neither is defined then it defaults to True
Ex/ Integers
def __bool__(self):
    return self != 0
bool(100) executes 100.__bool__() and returns result 100 != 0 so returns True ("Truthy")
bool(0) -> 0.__bool__() and returns 0 != 0 is False ("Falsey")
Ex/
bool([1, 2, 3]) -> True (len not zero)
bool([]) -> False
bool(None) -> False
if my_list:
    # code block
code block will execute iff my_+list is both None and not empty
if my_list is not None and len(my_list) > 0:
    # code block
bool('abc') -> True
bool('') -> False
bool(0) -> False
bool(0 + 0j) -> False
bool(Decimal('0.0')) -> False
bool(-1) -> True
"""