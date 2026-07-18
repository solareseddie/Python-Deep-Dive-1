# Random Samples
import random

print(random.choices(list('abc'), k=10))

l = list(range(10))
print(l)

print(random.choices(l, k=5))
print(random.sample(l, k=5))

suits = 'C', 'D', 'H', 'S'
ranks = tuple(range(2, 11)) + tuple('JKQA')

print(suits)
print(ranks)

deck = []
for suit in suits:
    for rank in ranks:
        deck.append(str(rank) +  suit)

print(deck)

deck = cards = [suit + str(rank) for suit in suits for rank in ranks]
print(deck)

print(random.choices(deck, k=10))

from collections import Counter

print(Counter(random.choices(deck, k=40)))

print(random.sample(deck, k=40))
print(Counter(random.sample(deck, k=40)))