# X or Y: if X is truthy then return X, else evaluate and return Y

print('a' or [1, 2])
print('' or [1, 2])
print(1 or 1/0)
# print(0 or 1/0)

s1 = None
s2 = ''
s3 = 'abc'

s1 = s1 or 'n/a'
s2 = s2 or 'n/a'
s3 = s3 or 'n/a'

print(s1, s2, s3)
print([] or [0])
print(None or [0])

# X and Y: if X is falsy then return X, else evaluate and return Y

print(None and 100)
print([] and [0])

a = 2
b = 0

if b == 0:
    print(0)
else:
    print(a/b)

print(b and a/b)

s1 = None
s2 = ''
s3 = 'abc'

# print(s1[0], s2[0], s3[0])
print((s1 and s1[0]) or 'n/a')
print((s2 and s2[0]) or 'n/a')
print((s3 and s3[0]) or 'n/a')

#help(bool)

print(not True)
print(not False)

print(bool('abc'))
print(bool(''))
print(not bool('abc'))
print(not bool(''))
print(not 'abc')
print(type(not 'abc'))
print(bool(None))
print(not None)
