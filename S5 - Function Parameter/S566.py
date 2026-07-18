a = (1, 2, 3)
print(type(a))
a = 1, 2, 3
print(type(a))
print(a)
a = (1)
print(type(a))
a = ('a')
print(type(a))
a = (1, )
print(type(a))
print(a)
a = 100,
print(type(a))
a = ()
print(type(a))
# a = ,
# a = (,)
print('*'*100)

a, b, c = [1, 'a', 3.14]
print(a, b, c)
(a, b, c) = [1, 2, 3]
print(a, b, c)
a, b = (1, 2)
print(a, b)
a, b = 10, 20
print(a, b)
a, b, c = 10, 20, 30
print(a, b, c)
a, b, c = 10, 'a', 3.14
print(a, b, c)
a, b, c = 10, {1, 2}, ['a', 'b']
print(a, b, c)
a, b = 10, 20
print(a, b)
a, b = b, a
print(a, b)
print('*'*100)

for e in 'XYZ':
    print(e)

a, b, c = 'XYZ'
print(a, b, c)
s = 'XYZ'
print(s[0])
s = {1, 2, 3}
# print(s[0])
s = {'p', 'y', 't', 'h', 'o', 'n'}
print(s)
for e in s:
    print(e)

a, b, c, d, e, f = s
print(a, b, c, d, e, f)

d = {'a': 1, 'b': 2, 'c': 3}
for e in d:
    print(e)

a, b, c = d

d = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
a, b, c, d = d
print(a, b, c, d)

d = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
d, a, b, c = d
print(a, b, c, d)
print('*'*100)

d = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
for e in d:
    print(e)
for e in d.values():
    print(e)

a, b, c, d = d.values()
print(a, b, c, d)

dict1 = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
for e in dict1.items():
    a, b = e
    print('key={0}, value={1}'.format(a, b))

for a, b in dict1.items():
    print(a, b)