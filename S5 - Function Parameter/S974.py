"""
Recap
positional arguments; specific; may have default values; *args collects and exhausts remaining positional arguments; * exhausts positional arguments
keyword-only arguments; key value pairs; after positional arguments have been exhausted; specific; may have default values; **kwargs collects in dictionary extra keyword arguments

a, b, c = 10, (Positional and c with default values; a, b required, may use keywords to match)
*args / *, (*args scoops up additional positional args; * indicates no more positional arguments)
kw1, kw2=100, (specific keyword only arguments; can have default values, non-default params mandatory; user must specify keyword arguments using keyword, if used * or *args must be used)
**kwargs (scoops up any additional keyword arguments)

Ex/
def func(a, b = 10):
def func(a, b, *args):
def func(a, b, *args, kw1, kw2=100):
def func(a, b=10, *, kw1, kw2=100):
def func(a, b, *args, kw1, kw2=100, **kwargs):
def func(a, b=10, *, kw1, kw2=100, **kwargs):
def func(*args):
def func(**kwargs):
def func(*args, **kwargs):

Typical Use Case: Python's print() function
print(*objects, sep='', end='\n', file=sys.stdout, flush=False)
*objects is just *args just renamed; then keyword arguments with default values follow

Typical Use Case: Modify behavior of console
def calc_hi_lo_avg(*args, log_to_console=False):
    hi = int(bool(args)) and max(args)
    lo = int(bool(args)) and min(args)
    avg = (hi + lo) / 2
    if log_to_console:
        print("high={0}, low={1}, avg={2}".format(hi, lo, avg))
    return avg

"""