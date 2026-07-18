import sys

print('==============================================')
print('Running main.py - module name: {0}'.format(__name__))

import S9131_mod1

# print(S9131_mod1)
# print(S9131_mod1.pprint_dict('main.globals', globals()))
# print(sys.path)
# print(sys.modules['S9131_mod1'])

print('importing module1 again...')
del globals()['S9131_mod1']

import S9131_mod1

print(S9131_mod1.pprint_dict('main.globals', globals()))

print('==============================================')
