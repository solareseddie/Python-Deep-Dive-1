"""
What's new in 3.6?
- Dictionaries maintain sort order: maintain key order
- Preserving order of **kwargs in function arguments: order in key word argument order
- Underscores in numeric literals: 1_000_000; readability
- f-strings: .format and oldstyle %f; now f'{numerator}/{denominator:0.3f}'
- Type annotations: type info to arguments and class variables etc..

Ex/
from typing import list

def squares(l: List[int]) -> List[int]:
    return [e ** 2 for e in l]

my_list: List[int] = [1, 2, 3, 4]
my_list, squares(my_list)

Will not force static typing

- Asynchronous enhancements: asynchronous programming
- Plus a lot more
"""