l = [1, 2, 3, 4, 5, 6]

a = l[0]
b = l[1:]
print(a)
print(b)

a, b = l[0], l[1:]
print(a)
print(b)

a, *b = l
print(a)
print(b)

s = {1, 2, 3}
# a = s[0]
# b = s[1:]

s = 'python'
a, *b = s
print(a)
print(b)

t = ('a', 'b', 'c')
a, *b = t
print(a)
print(b)

[a, b, c] = 'XYZ'
print(a)
print(b)
print(c)

a, b, *c = 'python'
print(a)
print(b)
print(c)

a, b, *c, d = 'python'
print(a)
print(b)
print(c)
print(d)

a, *b, c = 'XZ'
print(a)
print(b)
print(c)

s = 'python'

a, b, c, d = s[0], s[1], s[2:-1], s[-1]
# *c, = c
print(a)
print(b)
print(list(c))
print(d)

l1 = [1, 2, 3]
l2 = [4, 5, 6]
l = [*l1, *l2]
print(l)

l1 = [1, 2, 3]
s = 'abc'
print([*l1, *s])

l1 = [1, 2, 3]
s = {'x', 'y', 'z'}
print([*l1, *s])

s1 = 'abc'
s2 = 'cde'
print([*s1, *s2])
print({*s1, *s2})

s = {10, -99, 3, 'd'}
for c in s:
    print(c)

a, b, c, d = s
print(a, b, c, d)
a, b, *c = s
print(a, b, c)

print(s)
print(list(s))
*c, = s
print(c)

s1 = {1, 2, 3}
s2 = {3, 4, 5}

# print(s1 + s2)
print({*s1, *s2})

# help(set)

print(s1.union(s2))

s1 = {1, 2, 3}
s2 = {3, 4, 5}
s3 = {5, 6, 7}
s4 = {7, 8, 9}

print(s1.union(s2).union(s3).union(s4))
print(s1.union(s2, s3, s4))
print({*s1, *s2, *s3, *s4})
print([*s1, *s2, *s3, *s4])

d1 = {'key1': 1, 'key2': 2}
d2 = {'key2': 3, 'key4': 4}
print({*d1, *d2})       # only KEYS
print({**d1, **d2})     # key2 value of 3 bc it overrode it
print({**d2, **d1})
print({'a': 1, 'b':2, **d1, 'd':3})

a, b, e = [1, 2, 'XY']
print(a, b)
print(e)
c, d = e
print(c)
print(d)

a, b, (c, d) = [1, 2, 'XY']
print(a, b, c, d)

a, b, (c, d, *e) = [1, 2, 'python']
print(a, b, c, d, e)
print('-'*80)

l = [1, 2, 3, 4, 'python']
a, *b, (c, d, *e) = l
print(a, b, c, d, e)
print(l[0], l[1:-1], l[-1][0], l[-1][1], list(l[-1][2:]))
a, b, c, d, e = l[0], l[1:-1], l[-1][0], l[-1][1], list(l[-1][2:])
print(a, b, c, d, e)

l = (1, 2, 3, 4, ['a', 'b', 'c', 'd'])
a, *b, (c, d, *e) = l
print(a, b, c, d, e)