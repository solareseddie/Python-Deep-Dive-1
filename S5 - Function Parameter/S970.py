a, b, *c = 10, 20, 'a', 'b'
print(a)
print(b)
print(c)


def func1(a, b, *args):
    print(a)
    print(b)
    print(args)


func1(10, 20)
func1(10, 20, 1, 2, 3)


def avg(*args):
    print(args)


avg()
avg(10, 20)


def avg(*args):
    count = len(args)
    total = sum(args)
    return total / count


print(avg(2, 2, 4, 4))
# print(avg())


def avg(*args):
    count = len(args)
    total = sum(args)
    if count == 0:
        return 0
    else:
        return total / count


print(avg(2, 2, 4, 4))
print(avg())


def avg(*args):
    count = len(args)
    total = sum(args)
    return count and total / count


print(avg(2, 2, 4, 4))
print(avg())


def avg(a, *args):
    count = len(args) + 1
    total = sum(args) + a
    return total / count


print(avg(2, 2, 4, 4))
# print(avg())


def func1(a, b, c, *args):
    print(a)
    print(b)
    print(c)
    print(args)


l = [10, 20, 30, 40, 50]
# func1(l)
# func1(l, 'a', 'b')
func1(*l)