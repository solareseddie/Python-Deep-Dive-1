from functools import singledispatch
from html import escape
from numbers import Integral
from collections.abc import Sequence


@singledispatch
def htmlize(a):
    return escape(str(a))


print(htmlize.registry)
print(htmlize.dispatch(str))


@htmlize.register(Integral)
def htmlize_integral_number(a):
    return '{0}(<i>{1}</i>)'.format(a, str(hex(a)))


print(htmlize.registry)
print(htmlize.dispatch(int))
print(type(10))
print(isinstance(10, int))
print(isinstance(10, Integral))
print(isinstance(True, Integral))
print(htmlize.dispatch(bool))
print(htmlize(10))
print(htmlize(True))


@htmlize.register(Sequence)
def html_sequence(l):
    items = ('<li>{0}</li>'.format(htmlize(item)) for item in l)
    return '<ul>\n' + '\n'.join(items) + '\n</ul>'


@htmlize.register(str)
def html_str(s):
    return escape(s).replace('\n', '<br/>\n')


print(htmlize([1, 2, 3]))
print(htmlize((1, 2, 3)))
print(isinstance('python', Sequence))
print(htmlize('python 1 < 100'))
print(htmlize([1, 2, 3]))
print(htmlize((1, 2, 3)))


@htmlize.register(tuple)
def html_tuple(t):
    items = (escape(str(item)) for item in t)
    return '({0})'.format(', '.join(items))


print(htmlize.registry)
print(htmlize((1, 2, 3)))
print(htmlize([1, 2, 3]))


@singledispatch
def htmlize(a):
    return escape(str(a))


@htmlize.register(Integral)
def _(a):
    return '{0}(<i>{1}</i>)'.format(a, str(hex(a)))


@htmlize.register(Sequence)
def _(l):
    items = ('<li>{0}</li>'.format(htmlize(item)) for item in l)
    return '<ul>\n' + '\n'.join(items) + '\n</ul>'


@htmlize.register(str)
def _(s):
    return escape(s).replace('\n', '<br/>\n')


print(htmlize.registry)
print(htmlize(100))
print(htmlize([1, 2, 3]))
print(_)
print(htmlize.dispatch(Integral))
print(htmlize.dispatch(str))
print(htmlize.dispatch(Sequence))

a, _, c = 1, 2, 3
print(a)
print(_)
print(c)

a, *_, c = 1, 2, 3, 4, 5
print(a)
print(_)
print(c)