# Random Choices

import random

l = [10, 20, 30, 40, 50]

random_index = random.randrange(len(l))
print(l[random_index])

l = list(range(1000))
randoms = []

for _ in range(5):
    randoms.append(l[random.randrange(len(l))])

print(randoms)

random.choice(l)

randoms = []

for _ in range(5):
    randoms.append(random.choice(l))

print(randoms)

randoms = [random.choice(l) for _ in range(5)]
print(randoms)

randoms = random.choices(l, k=5)
print(randoms)
print()

l = [1, 2, 3, 4]

randoms = [random.choice(l) for _ in range(10)]
print(randoms)
randoms = random.choices(l, k=10)
print(randoms)
print()

l = ['a', 'b', 'c']

for _ in range(10):
    print(random.choices(l, k=5))

print()
weights = [10, 1, 1]

for _ in range(10):
    print(random.choices(l, k=5, weights=weights))

from collections import namedtuple

Freq = namedtuple('Freq', ['count', 'freq'])


def freq_counts(lst):
    total = len(lst)
    return {k: Freq(lst.count(k), 100 * lst.count(k) / total) for k in set(lst)}


print()
print(freq_counts(random.choices(l, k=100_000)))
weights = [8, 1, 1]
print(freq_counts(random.choices(l, k=100_000, weights=weights)))
weights = [7, 1, 2]
print(freq_counts(random.choices(l, k=100_000, weights=weights)))
cum_weights = [7, 8, 10]
print(freq_counts(random.choices(l, k=100_000, cum_weights=cum_weights)))
print()

from time import perf_counter

random.seed(0)

denoms = random.choices([0, 1], k=10_000_000)

start = perf_counter()
for d in denoms:
    if d == 0:
        continue
    else:
        10 / d

end = perf_counter()
print(f'Avg elapsed time: {(end - start)/len(denoms):.15f} seconds')

start = perf_counter()
for d in denoms:
    try:
        10 / d
    except ZeroDivisionError:
        pass

end = perf_counter()
print(f'Avg elapsed time: {(end - start)/len(denoms):.15f} seconds')

print()
random.seed(0)
denoms = random.choices([0, 1], k=10_000_000, weights = [9, 1])

start = perf_counter()
for d in denoms:
    if d == 0:
        continue
    else:
        10 / d

end = perf_counter()
print(f'Avg elapsed time: {(end - start)/len(denoms):.15f} seconds')

start = perf_counter()
for d in denoms:
    try:
        10 / d
    except ZeroDivisionError:
        pass

end = perf_counter()
print(f'Avg elapsed time: {(end - start)/len(denoms):.15f} seconds')
