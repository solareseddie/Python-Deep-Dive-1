"""Lambda and Sorting"""
# help(sorted)

l = [1, 5, 4, 10, 9, 6]
print(sorted(l))
print(l)

l = ['c', 'B', 'D', 'a']
print(sorted(l))
print(ord('a'), ord('A'))

print(sorted(l, key=lambda s: s.upper()))

d = {'def': 300, 'abc': 200, 'ghi': 100}
print(d)

for e in d:
    print(e)

print(sorted(d))
print(sorted(d, key = lambda e: d[e]))


def dist_sq(x):
    return x.real**2 + x.imag**2


print(dist_sq(1 + 1j))

l = [3+3j, 1-1j, 0, 3]
# print(sorted(l)) DOES NOT WORK FOR COMPLEX
print(sorted(l, key=dist_sq))
print(sorted(l, key= lambda x: x.real**2 + x.imag**2))

l = ['Cleese', 'Idle', 'Palin', 'Chapman', 'Gilliam', 'Jones']
print(sorted(l))
print(sorted(l, key = lambda x: x[-1]))

l = ['Idle', 'Cleese', 'Palin', 'Chapman', 'Gilliam', 'Jones']
print(sorted(l, key = lambda x: x[-1]))