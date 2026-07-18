"""
Sentinel Values for Parameter Defaults
Often we specify the default function as None. This allows if the user specified an argument for that parameter or not.
Potential issue; what happens if we need to differentiate between
- a non-None value was provided for the argument
- a None value was provided for the argument
- the argument was not provided at all
"""

def validate(a = None):
    if a is not None:
        print('argument was provided')
    else:
        print('argument was NOT provided')


validate()
validate(10)
validate(None)
validate(a=None)

a = object()
print(id(a))
b = object()
print(id(b))

_sentinel = object()


def validate(a = _sentinel):
    if a is not _sentinel:
        print('argument was provided')
    else:
        print('argument was NOT provided')


validate()
validate(10)
validate(None)


def validate(a = object()):
    if a is not object():
        print('argument was provided')
    else:
        print('argument was NOT provided')


validate()
validate(10)
validate(None)


def validate(a = object()):
    default_a = validate.__defaults__[0]
    if a is not default_a:
        print('argument was provided')
    else:
        print('argument was NOT provided')

validate()
validate(10)
validate(None)


def validate(a=object(), b=object(), *, kw=object()):
    default_a = validate.__defaults__[0]
    default_b = validate.__defaults__[1]
    default_kw = validate.__kwdefaults__['kw']

    if a is not default_a:
        print('argument a was provided')
    else:
        print('argument a was NOT provided')

    if b is not default_b:
        print('argument b was provided')
    else:
        print('argument b was NOT provided')

    if kw is not default_kw:
        print('argument kw was provided')
    else:
        print('argument kw was NOT provided')


validate(100, 200, kw=None)
validate(b=200, kw=None)
validate(200)
