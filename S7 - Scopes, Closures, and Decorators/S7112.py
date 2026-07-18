from tokenize import maybe


def timed(fn, reps):
    from time import perf_counter

    def inner(*args, **kwargs):
        total_elapsed = 0
        for i in range(reps):
            start = perf_counter()
            result = fn(*args, **kwargs)
            end = perf_counter()
            total_elapsed += end - start

        avg_run_time = total_elapsed / reps
        print('Average run time: {0:.6f}s ({1} reps)'.format(avg_run_time, reps))
        return result

    return inner


def calc_fib_recurse(n):
    return 1 if n < 3 else calc_fib_recurse(n-1) + calc_fib_recurse(n-2)


def fib(n):
    return calc_fib_recurse(n)


fib = timed(fib, 5)
print(fib(28))


def dec(fn):
    print('Running dec')

    def inner(*args, **kwargs):
        print('Running inner')
        return fn(*args, **kwargs)

    return inner


def my_func():
    print('Running my_func')


my_func = dec(my_func)
my_func()


def dec_factory():
    print('Running dec_factory')

    def dec(fn):
        print('Running dec')

        def inner(*args, **kwargs):
            print('Running inner')
            return fn(*args, **kwargs)

        return inner
    return dec


dec = dec_factory()


@dec
def my_func():
    print('Running my_func')


my_func()


@dec_factory()
def my_func():
    print('Running my_func')


def my_func():
    print('Running my_func')


my_func = dec_factory()(my_func)
print("*"*80)


def dec_factory(a, b):
    print('Running dec_factory')

    def dec(fn):
        print('Running dec')

        def inner(*args, **kwargs):
            print('Running inner')
            print('a={0}, b={1}'.format(a, b))
            return fn(*args, **kwargs)

        return inner
    return dec


dec = dec_factory(10, 20)


@dec
def my_func():
    print('Running my_func')


my_func()


@dec_factory(100, 200)
def my_func():
    print('Running my_func')


my_func()
my_func = dec_factory(150, 250)(my_func)
my_func()
print("*"*80)


def timed(reps):
    def dec(fn):
        from time import perf_counter

        def inner(*args, **kwargs):
            total_elapsed = 0
            for i in range(reps):
                start = perf_counter()
                result = fn(*args, **kwargs)
                end = perf_counter()
                total_elapsed += end - start

            avg_run_time = total_elapsed / reps
            print('Average run time: {0:.6f}s ({1} reps)'.format(avg_run_time, reps))
            return result

        return inner
    return dec


@timed(15)
def fib(n):
    return calc_fib_recurse(n)


print(fib(28))