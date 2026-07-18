# Dictionary Ordering

from sys import version_info

print(version_info)

d = {'b': 1, 'a': 2}
print(d.keys(), d.values(), d.items())

d['x'] = 3
print(d.keys(), d.values(), d.items())

del d['a']
print(d.keys(), d.values(), d.items())

d['a'] = 1
print(d.keys(), d.values(), d.items())

print(d.items())
print(d)

print(d)
print(d.popitem())
print(d)

d1 = {'a': 1, 'b': 200}
d2 = {'a': 100, 'd': 300, 'c': 400}

d1.update(d2)
print(d1)

# moved_to_end(key, last=True)
# popitem(last=True)
# reversed()

d = {'a': 1, 'b': 2, 'c': 3}
print('start: ', d)
d['a'] = d.pop('a')
print('moved a to end: ', d)

d = {'a': 1, 'b': 2, 'c': 3, 'x': 100, 'y': 200}

# want c a b x y order

print('start: ', d)
d['c'] = d.pop('c')
print('moved c to end: ', d)

for i in range(len(d) - 1):
    key = next(iter(d.keys()))
    d[key] = d.pop(key)

print('moved c to front: ', d)

d = {'a': 1, 'b': 2, 'c': 3, 'x': 100, 'y': 200}
print('start: ', d)
d.popitem()
print('pop last item: ', d)

d = {'a': 1, 'b': 2, 'c': 3, 'x': 100, 'y': 200}
print('start: ', d)
key = next(iter(d.keys()))
d.pop(key)
print('after pop first item: ', d)