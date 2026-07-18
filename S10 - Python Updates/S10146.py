import zoneinfo
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import dateutil
import pytz

# for tz in pytz.all_timezones:
#     print(tz)
#
# for tz in sorted(zoneinfo.available_timezones()):
#     print(tz)

now_utc_naive = datetime.utcnow()
print(now_utc_naive)

now_utc_aware = now_utc_naive.replace(tzinfo=timezone.utc)
print(now_utc_aware)

pytz.utc.localize(now_utc_naive)

tz_melbourne = pytz.timezone('Australia/Melbourne')
print(tz_melbourne)
now_utc_aware.astimezone(tz_melbourne)
now_utc_aware.astimezone(pytz.timezone('Australia/Melbourne'))
print(dateutil.parser.parse("12/31/2021 1:45:56 PM"))

tz_zi_dublin = ZoneInfo('Europe/Dublin')
print(tz_zi_dublin)

print(now_utc_aware.astimezone(tz_zi_dublin))

print("*" * 120)

import math

print(math.gcd(27, 45))
print(math.gcd(27, 45, 18, 15))
print(math.lcm(2, 3, 4))

print("*" * 120)

d1 = {'a': 1, 'b': 2, 'c': 3}
d2 = {'c': 30, 'd': 40}

print({**d1, **d2})

from collections import ChainMap

merged = ChainMap(d1, d2)
print(merged['a'], merged['b'], merged['c'], merged['d'])

print([1, 2, 3] + [4, 5, 6])

a = [1, 2, 3]
a.extend([4, 5, 6])
print(a)

s1 = {'a', 'b', 'c'}
s2 = {'c', 'd'}

print(s1 | s2)

print(d1 | d2)
print(d2 | d1)

print({**d2, **d1})
print({**d1, **d2})

print("*" * 120)

data = [
    "(log) [2022-03-01T13:30:01] Log record 1",
    "(log) [2022-03-01T13:30:02] Log record 2",
    "(log) [2022-03-01T13:30:03] Log record 3",
    "(log) [2022-03-01T13:30:04] Log record 4",
]

clean = [s.replace("(log) ", '') for s in data]
print(clean)

print("--abc".lstrip('---'))
print("--?abc--?".lstrip('-?'))

clean = [s.lstrip("(log) ") for s in data]
print(clean)

data2 = [
    "(log) log: [2022-03-01T13:30:01] Log record 1",
    "(log) log: [2022-03-01T13:30:02] Log record 2",
    "(log) log: [2022-03-01T13:30:03] Log record 3",
    "(log) log: [2022-03-01T13:30:04] Log record 4",
]

clean = [s.lstrip("(log) ") for s in data2]
print(clean)

clean = [s.replace("(log) ", '') for s in data2]
print(clean)

print([s.removeprefix("(log) ") for s in data])
print([s.removeprefix("(log) ") for s in data2])
print([s.removeprefix("(log??) ") for s in data2])