def func1(a, b, c):
    print(a, b, c)


func1(1, 2, 3)
func1(1, c=3, b=2)
func1(c=3, b=2, a=1)


def func1(a, b, *args):
    print(a, b, args)


func1(1, 2, 3, 4)


def func1(a, b, *args, d):
    print(a, b, args, d)


func1(1, 2, 3, 4, d=5)


def func1(*args, d):
    print(args, d)


func1(1, 2, 3, d='a')
func1(d='a')


def func(*, d):
    print(d)


# func(1, 2, 3, d=100)
func(d=100)


def func(a, b, *, d):
    print(a, b, d)


# func(1, 2, 3, d=4)
func(1, 2, d=4)


def func(a, b=2, *args, d):
    print(a, b, args, d)


func(1, 5, 3, 4, d='a')


def func(a, b=20, *args, d=0, e):
    print(a, b, args, d, e)


func(5, 4, 3, 2, 1, e='all engines running')
func(0, 600, d='good morning', e='python!')
func(11, 'm/s', 24, 'mph', d='unladen', e='swallow')