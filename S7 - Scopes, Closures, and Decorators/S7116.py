from html import escape
from decimal import Decimal


def html_escape(arg):
    return escape(str(arg))


def html_int(a):
    return '{0}(<i>{1}</i>)'.format(a, str(hex(a)))


def html_real(a):
    return '{0}:.2f'.format(round(a, 2))


def html_str(s):
    return html_escape(s).replace('\n', '<br/>\n')


def html_list(l):
    items = ('<li>{0}</li>'.format(htmlize(item)) for item in l)
    return '<ul>\n' + '\n'.join(items) + '\n</ul>'


def html_dict(d):
    items = ('<li>{0}={1}</li'.format(html_escape(k), htmlize(v)) for k, v in d.items())
    return '<ul>\n' + '\n'.join(items) + '\n</ul>'


def html_set(arg):
    return html_list(arg)


def htmlize(arg):
    registry = {
        object: html_escape,
        int: html_int,
        float: html_real,
        Decimal: html_real,
        list: html_list,
        tuple: html_list,
        set: html_set,
        dict: html_dict
    }

    fn = registry.get(type(arg), registry[object])
    return fn(arg)


def singledispatch(fn):
    registry = {}

    registry[object] = fn

    def inner(arg):
        return registry[object](arg)

    return inner


@singledispatch
def htmlize(a):
    return escape(str(a))


print(htmlize('1 < 100'))


def singledispatch(fn):
    registry = {}

    registry[object] = fn
    registry[int] = lambda a: '{0}(<i>{1}</i>)'.format(a, str(hex(a)))
    registry[str] = lambda s: escape(s).replace('\n', '<br/>\n')

    def inner(arg):
        return registry.get(type(arg), registry[object])(arg)

    return inner


@singledispatch
def htmlize(a):
    return escape(str(a))


print(htmlize('1 < 100'))
print(htmlize(100))


def singledispatch(fn):
    registry = {}
    registry[object] = fn

    def decorated(arg):
        return registry.get(type(arg), registry[object])(arg)

    def register(type_):
        def inner(fn):
            registry[type_] = fn
            return fn
        return inner

    def dispatch(type_):
        return registry.get(type_, registry[object])

    decorated.register = register
    decorated.dispatch = dispatch
    # decorated.registry = registry

    return decorated


@singledispatch
def htmlize(a):
    return escape(str(a))


print(htmlize('1 < 100'))


@htmlize.register(int)
def html_int(a):
    return '{0}(<i>{1}</i>)'.format(a, str(hex(a)))


print(htmlize(200))


@htmlize.register(tuple)
@htmlize.register(list)
def html_sequence(l):
    items = ('<li>{0}</li>'.format(htmlize(item)) for item in l)
    return '<ul>\n' + '\n'.join(items) + '\n</ul>'


print(htmlize([1, 2, 3]))
print(htmlize((4, 5, 6)))

print(htmlize.dispatch(int))

print(htmlize(100))
print(htmlize(True))

from numbers import Integral


@singledispatch
def htmlize(a):
    return escape(str(a))


@htmlize.register(Integral)
def html_integral_number(a):
    return '{0}(<i>{1}</i>)'.format(a, str(hex(a)))


print(isinstance(10, Integral))
print(isinstance(True, Integral))
print(htmlize(10))


@htmlize.register(int)
@htmlize.register(bool)
def html_integral_number(a):
    return '{0}(<i>{1}</i>)'.format(a, str(hex(a)))


print(htmlize(10))
print(htmlize(True))

from collections.abc import Sequence

print(isinstance([1, 2, 3], Sequence))
print(isinstance((1, 2, 3), Sequence))

@htmlize.register(Sequence)
def html_sequence(l):
    items = ('<li>{0}</li>'.format(htmlize(item)) for item in l)
    return '<ul>\n' + '\n'.join(items) + '\n</ul>'


print(type([1, 2, 3]) is Sequence)