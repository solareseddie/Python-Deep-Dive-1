"""
Decorators - Part 2
Decorator Parameters
We previously saw decorators that can handle some arguments

@wraps(fn)
def inner():
    ...

@lru_cache(maxsize=256)
def factorial():
    ...

Looks different from decorators we have been using

@timed
def fibonacci(n):
    ...

no function calls!

The timed decorator

def timed(fn):
    from time import perf_counter

    def inner(*args, **kwargs):
        total_elapsed = 0
        for i in range(10):
            start = perf_counter()
            result = fn(*args, **kwargs)
            total_elapsed += (perf_counter() - start)
        avg_elapsed = total_elapsed / 10
        print(avg_elapsed)
        return result
    return inner


@timed
def my_func():
    ...

or

my_func = timed(my_func)

There is a hardcoded value of 10 here. Not a good idea!

One approach

def timed(fn, reps):
    from time import perf_counter

    def inner(*args, **kwargs):
        total_elapsed = 0
        for i in range(reps):
            start = perf_counter()
            result = fn(*args, **kwargs)
            total_elapsed += (perf_counter() - start)
        avg_elapsed = total_elapsed / reps
        print(avg_elapsed)
        return result
    return inner

Added reps rather than 10, we can do the following

my_func = timed(my_func, 10)

We can't use the @ syntax decorator (e.g. @timed(10))
Timed is a function that returns that inner closure that contains our original function

In order for this to work as intended

@timed(10)
def my_func():
    ...

timed(10) will need to return our original timed decorator when called

dec = timed(10) <- timed(10) returns a decorator

@dec
def my_func():
    ...

Nested closures

def outer(reps):
    def timed(fn):
        from time import perf_counter

        def inner(*args, **kwargs):
            total_elapsed = 0
            for i in range(reps):
                start = perf_counter()
                result = fn(*args, **kwargs)
                total_elapsed += (perf_counter() - start)
            avg_elapsed = total_elapsed / reps
            print(avg_elapsed)
            return result
        return inner
    return timed


free variable bound to reps in outer
calling outer(n) returns our original decorator with reps set to n (free variable)

my_func = outer(10)(my_func)

which equals

@outer(10)
def my_func():
    ...

Decorator Factories
The outer function is not itself a decorator, it returns a decorator when called
Any arguments that passed to outer can be referenced as free variables inside our decorator
We call this outer function a decorator factory function (function that creates a decorator each time its called)

To wrap things up

@outer(10)
def my_func():
    ...

It would make sense to write

@timed(10)
def my_func()
    ...

All we need to do is change the name of outer and timed functions

def timed(reps):
    def dec(fn):
        from time import perf_counter

        @wraps(fn)
        def inner(*args, **kwargs):
            total_elapsed = 0
            for i in range(reps):
                start = perf_counter()
                result = fn(*args, **kwargs)
                total_elapsed += (perf_counter() - start)
            avg_elapsed = total_elapsed / reps
            print(avg_elapsed)
            return result
        return inner
    return dec

@timed(10)
def my_func():
    ...
"""