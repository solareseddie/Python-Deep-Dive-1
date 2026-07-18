"""
Random Seeds
Part of the standard library
Random numbers, sequences, or choose random items
Don't get repeatability; hard to reproduce program with random numbers if we get a bug
No such thing as truly random - algorithm for pseudo-random numbers; random numbers are evenly distributed
Depends on seed value, if you generate same seed will get same sequence of random numbers (set seed random w/ sys time)
Setting seed to specific number gives us good for debugging purposes; in prod remove constant seed
"""
import random

for _ in range(10):
    print(random.randint(10, 20), random.random())

print()
random.seed(0)

for _ in range(10):
    print(random.randint(10, 20), random.random())

print()
random.seed(0)

for _ in range(10):
    print(random.randint(10, 20), random.random())

print()
random.seed(0)

for _ in range(10):
    print(random.randint(10, 20), random.random())

print()


def generate_random_stuff(seed=None):
    random.seed(seed)
    results = []

    for _ in range(5):
        results.append(random.randint(0, 5))

    characters = list('abc')
    random.shuffle(characters)
    results.append(characters)

    for _ in range(5):
        results.append(random.gauss(0, 1))

    return results


print(generate_random_stuff())
print(generate_random_stuff())
print(generate_random_stuff())
print()
print(generate_random_stuff(0))
print(generate_random_stuff(0))
print(generate_random_stuff(0))
print()
print(generate_random_stuff(100))
print(generate_random_stuff(100))
print()
print(generate_random_stuff(50))
print(generate_random_stuff(50))
print()
print(generate_random_stuff(25))
print(generate_random_stuff(25))
print()


def freq_analysis(lst):
    return {k: lst.count(k) for k in set(lst)}


lst = [random.randint(1, 10) for _ in range(1_000_000)]
print(freq_analysis(lst))

d = freq_analysis([random.randint(1, 10) for _ in range(1_000_000)])
print(d)
total = sum(d.values())
print(total)
print({k: v / total * 100 for k, v in d.items()})

from collections import Counter

print(Counter([random.randint(1, 10) for _ in range(1_000_000)]))