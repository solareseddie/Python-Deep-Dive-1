import sys
import collections

print(sys)
print(collections)

mod_name = 'math'

import importlib

print(importlib)

importlib.import_module(mod_name)

print('math' in sys.modules)
print('fractions' in sys.modules)

# print(math.sqrt(2))
print('math' in globals())

# Import math as math2
# math2 = sys.modules['math']
math2 = importlib.import_module(mod_name)

print('math2' in globals())
print(id(math2))
print(id(sys.modules['math']))

print(math2.sqrt(2))
print(math2)
print(importlib)

fractions = importlib.import_module('fractions')
print(fractions)

# finders - looks for a module;
# loaders - loads the module; load/compile/exec/cache
# finder + loader == importer

print(fractions.__spec__)

print(sys.meta_path)

import math
import importlib.util

print(math.__spec__)

# import module1

importlib.util.find_spec('decimal')

with open('S9132_module1.py', 'w') as code_file:
    code_file.write("print('running module1.py...')\n")
    code_file.write('a=100\n')

print(importlib.util.find_spec('S9132_module1'))

import S9132_module1
print('S9132_module1.py' in globals())
print(S9132_module1.a)

import os

ext_module_path = os.environ['HOMEPATH']
print(ext_module_path)

file_abs_path = os.path.join(ext_module_path, 'module2.py')
with open(file_abs_path, 'w') as code_file:
    code_file.write("print('running module2.py...')\n")
    code_file.write("x = 'python'\n")

print(importlib.util.find_spec('module2'))
print(sys.path)
sys.path.append(ext_module_path)
print(sys.path)
print(importlib.util.find_spec('module2'))

import module2
print(module2.x)
