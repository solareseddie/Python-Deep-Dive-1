def fact(n):
    return 1 if n < 2 else n * fact(n - 1)


print(fact(3))
print(fact(4))

results = list(map(fact, range(6)))
print(results)

for x in results:
    print(x)

l1 = [1, 2, 3, 4, 5]
l2 = [10, 20, 30]
l3 = [100, 200, 300, 400]

results = list(map(lambda x, y, z: x + y + z, l1, l2, l3))
print(results)

results = map(lambda x, y: x + y, l1, l2, l3)
print(results)
# for x in results:
#     print(x)

x = range(25)
print(x)
# for i in x:
#     print(i)
# for i in x:
#     print(i)

print(list(filter(lambda x: x % 3 == 0, range(25))))
print(list(filter(None, [1, 0, 4, 8, '', 'a', None, True, False])))

l1 = [1, 2, 3, 4]
l2 = [10, 20, 30, 40]
l3 = 'python'

print(zip(l1, l2, l3))
results = list(zip(l1, l2, l3))
for x in results:
    print(x)
for x in results:
    print(x)

print(list(zip(range(10000), 'python')))

l = range(10)
print(l)
print(list(l))
print(list(l))

print(list(map(fact, l)))
results = [fact(n) for n in range(10)]
print(results)

results = (fact(n) for n in range(10))
print(results)
for x in results:
    print(x)
for x in results:
    print(x)

results = list((fact(n) for n in range(10)))
print(results)

l1 = [1, 2, 3, 4, 5, 6]
l2 = [10, 20, 30, 40]

print(list(map(lambda x, y: x + y, l1, l2)))
print([x + y for x, y in zip(l1, l2)])

print(list(filter(lambda x: x % 2 == 0, map(lambda x, y: x + y, l1, l2))))
print([x + y for x, y in zip(l1, l2) if x % 2 == 0])
print((x + y for x, y in zip(l1, l2) if x % 2 == 0))



