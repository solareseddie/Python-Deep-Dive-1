"""
Timing code using timeit
We looked at decorators and timing decorators and time functions
Sometimes we want to time a chunk of code as opposed to a module
timeit module alternative that works here; will turn off garbage collection; called from command line as well
"""
from timeit import timeit

# help(timeit)

print(globals())
print(locals())

import math

print(math.sqrt(2))

from math import sqrt

print(sqrt(2))

# timeit(stmt='math.sqrt(2)')

print(timeit(stmt='math.sqrt(2)', setup='import math'))
print(timeit(stmt='sqrt(2)', setup='from math import sqrt'))
print('math' in globals())
print(timeit(stmt='math.sqrt(2)', globals=globals()))

import random

l = random.choices(list('python'), k=500)
print('l' in globals())
print('m' in globals())

timeit(stmt='random.choice(l)', setup='import random', globals=globals())


def pick_random():
    randoms = random.choices(list('python'), k=500)
    print('randoms' in locals())
    return timeit(stmt='random.choice(randoms)', setup='import random', globals=locals())


print('randoms' in globals())
print(pick_random())


def pick_random(lst):
    return random.choice(lst)


print('pick_random' in globals())
print('l' in globals())
print(timeit(stmt='pick_random(l)', globals=globals()))