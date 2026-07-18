"""
Default Values
What happens at run time when module is loaded: all code is executed immediately
Module Code
a = 10; integer 10 is created and a references it
def func(a): print(a); function is created and func references it
func(a); the function is executed
Default Values
def func(a=10): print(a); function is created and func references it; int object 10 is evaluated and created and assigned for a
func(); execute function; by the time this happens, default a alreadyu evaluated and assigned; not re-evaluated again
Consider this:
Want to create function that will log to console date/time; want it to be optional

from datetime import datetime

def log(msg, *, dt=datetime.utcnow()):
    print('{0}: {1}'.format(dt, msg))


log('message 1') -> timestamp + message
#CODE BLOCK
log('message 2') -> Identical Timestamp and message

Object dt was done when def runs not when function is called

Solution Pattern
We set default dt to None
Inside function test to see if dt is None (still optional value)
If dt is None, set it to current date/time else use dt specified

from datetime import datetime

def log(msg, *, dt=None):
    dt = dt or datetime.now()
    print('{0}: {1}'.format(dt, msg))

Always beware of using a mutable object or callable for argument default
"""
from datetime import datetime

print(datetime.now())
print(datetime.now())
print(datetime.now())


def log(msg, *, dt=datetime.now()):
    print('{0}: {1}'.format(dt, msg))


log('message1', dt='2001-01-01 00:00:00.000')
log('message2')
log('message3')
log('message4')
log('message5')
print()


def log(msg, *, dt=None):
    dt = dt or datetime.now()
    #if not dt:
    #   dt = datetime.now()
    print('{0}: {1}'.format(dt, msg))


log('message 1')
log('message 2')
log('message 3')
log('message 4')
log('message 5')

my_list = [1, 2, 3]


def func(a=my_list):
    print(a)


func()
func(['a', 'b', 'c'])
my_list.append(4)
print(my_list)
func()


my_list = (1, 2, 3)


def func(a=my_list):
    print(a)


func()
# my_list.append(4)
print(my_list)
func()