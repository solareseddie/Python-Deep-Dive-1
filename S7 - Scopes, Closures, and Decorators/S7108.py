def timed(fn):
    from time import perf_counter
    from functools import wraps

    @wraps(fn)
    def inner(*args, **kwargs):
        start = perf_counter()
        result = fn(*args, **kwargs)
        end = perf_counter()
        elapsed = end - start

        args_ = [str(a) for a in args]
        kwargs_ = ['{0}={1}'.format(k, v) for (k, v) in kwargs.items()]
        all_args = args_ + kwargs_
        args_str = ','.join(all_args)

        print("{0}({1}) took {2:.6f}s to run.".format(fn.__name__, args_str, elapsed))
        return result

    return inner


# Recursion
print("*"*20, "RECURSION", "*"*20)
def calc_recursive_fib(n):
    if n <= 2:
        return 1
    else:
        return calc_recursive_fib(n-1) + calc_recursive_fib(n-2)


@timed
def fib_recursive(n):
    return calc_recursive_fib(n)


print(fib_recursive(10))
print(fib_recursive(20))
print(fib_recursive(30))
print(fib_recursive(40))

# Loop
print("*"*20, "LOOP", "*"*20)
@timed
def fib_loop(n):
    fib_1 = 1
    fib_2 = 1
    for i in range(3, n+1):
        fib_1, fib_2 = fib_2, fib_1 + fib_2
    return fib_2


print(fib_loop(10))
print(fib_loop(20))
print(fib_loop(30))
# print(fib_loop(40))

# Reduce
print("*"*20, "REDUCE", "*"*20)

from functools import reduce

@timed
def fib_reduce(n):
    initial = (1, 0)
    dummy = range(n)
    fib_n = reduce(lambda prev, n: (prev[0] + prev[1], prev[0]), dummy, initial)
    return fib_n[0]


print(fib_reduce(10))
print(fib_reduce(20))
print(fib_reduce(30))
print(fib_reduce(40))

for i in range(10):
    fib_loop(100)


def timed(fn, count):
    from time import perf_counter
    from functools import wraps

    @wraps(fn)
    def inner(*args, **kwargs):
        elapsed_total = 0
        elapsed_count = 0

        for i in range(count):
            print('Running iteration {0}'.format(i+1))
            start = perf_counter()
            result = fn(*args, **kwargs)
            end = perf_counter()
            elapsed = end - start
            elapsed_total += elapsed
            elapsed_count += 1

        args_ = [str(a) for a in args]
        kwargs_ = ['{0}={1}'.format(k, v) for (k, v) in kwargs.items()]
        all_args = args_ + kwargs_
        args_str = ','.join(all_args)

        elapsed_avg = elapsed_total / elapsed_count
        print("{0}({1}) took {2:.6f}s to run.".format(fn.__name__, args_str, elapsed_avg))
        return result

    return inner


def fib_reduce(n):
    initial = (1, 0)
    dummy = range(n)
    fib_n = reduce(lambda prev, n: (prev[0] + prev[1], prev[0]), dummy, initial)
    return fib_n[0]

fib_reduce = timed(fib_reduce, 15)
print(fib_reduce(100))