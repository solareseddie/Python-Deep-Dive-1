import operator

print(dir(operator))

print(1 + 2)
print(operator.add(1, 2))
print(operator.mul(2, 3))
print(operator.truediv(3, 2))
print(operator.floordiv(13, 2))
print(13 // 2)

from functools import reduce

print(reduce(lambda x, y: x * y, [1, 2, 3, 4]))
print(reduce(operator.mul, [1, 2, 3, 4]))

print(operator.lt(10, 3))
print(operator.is_('abc', 'abc'))
print(operator.eq('abc', 'abc'))

from operator import is_

print(is_('abc', 'def'))
print(is_('abc', 'abc'))

print(operator.truth([]))
print(operator.truth([1]))
print("-" * 80)

my_list = [1, 2, 3, 4]
print(my_list[1])
print(operator.getitem(my_list, 1))

my_list[1] = 100
print(my_list)
del my_list[3]
print(my_list)

my_list = [1, 2, 3, 4]
operator.setitem(my_list, 1, 100)
print(my_list)
operator.delitem(my_list, 3)
print(my_list)
print("-" * 80)

f = operator.itemgetter(2)
print(type(f))
my_list = [1, 2, 3, 4]
print(f(my_list))
s = 'python'
print(f(s))

f = operator.itemgetter(2, 3)
print(type(f))
my_list = [1, 2, 3, 4]
print(f(my_list))
print(f('python'))
print("-" * 80)


class MyClass:
    def __init__(self):
        self.a = 10
        self.b = 20
        self.c = 30

    def test(self):
        print('test method running')


obj = MyClass()
print(obj)
print(obj.a, obj.b, obj.c)
obj.test()

print(operator.attrgetter('a'))
prop_a = operator.attrgetter('a')
print(prop_a(obj))

my_var = 'b'
print(operator.attrgetter(my_var))
prop_b = operator.attrgetter(my_var)
print(prop_b(obj))
my_var = 'c'
print(prop_b(obj))

a, b, test = operator.attrgetter('a', 'b', 'test')(obj)
print(a, b, test)
test()

f = lambda x: x.a
print(f(obj))

x = [1, 2, 3, 4]
f = lambda x: x[2]
print(f(x))

f = lambda x: (x[2], x[3])
print(f(x))

a = 5 + 10j
print(a, a.real, a.imag)

l = [5-10j, 3 + 3j, 2 - 100j]
print(sorted(l, key= lambda x: x.real))
print(sorted(l, key= operator.attrgetter('real')))

l = [(2, 3, 4), (1, 3, 5), (6,), (4, 100)]
print(sorted(l, key = lambda x: x[0]))
print(sorted(l, key = operator.itemgetter(0)))
print("-" * 80)

obj = MyClass()
f = operator.attrgetter('test')
print(f(obj))
f(obj)()

f = operator.methodcaller('test')
f(obj)


class MyClass:
    def __init__(self):
        self.a = 10
        self.b = 20

    def test(self, c, d, *, e):
        print(self.a, self.b, c, d, e)


obj = MyClass()
print(obj.a)
print(obj.b)
print(obj.test)
obj.test(100, 200, e = 300)

operator.methodcaller('test', 100, 200, e = 300)(obj)

f = operator.attrgetter('test')
print(f(obj))
f(obj)(10, 20, e = 300)