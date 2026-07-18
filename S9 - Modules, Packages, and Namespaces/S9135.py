import os


def create_module_file(module_name, **kwargs):
    """Create a module file named <module_name>.py
    Module has a single function (print_values) that will print
    out the supplied (stringified) kwargs"""

    module_file_name = f'{module_name}.py'
    # module_file_name = '{0}.py'.format(module_file_name)
    module_rel_file_path = module_file_name
    module_abs_file_path = os.path.abspath(module_rel_file_path)

    with open(module_abs_file_path, 'w') as f:
        f.write(f'# {module_name}.py\n\n')
        f.write(f"print('running {module_file_name}...')\n\n")
        f.write(f'def print_values():\n')
        for key, value in kwargs.items():
            f.write(f"\tprint('{str(key)}', '{str(value)}')\n")


create_module_file('S9135_test', k1=10, k2='python')

import S9135_test

print(S9135_test)
S9135_test.print_values()

create_module_file('S9135_test', k1=10, k2='python', k3='cheese')

import S9135_test

S9135_test.print_values()
print(id(S9135_test))

import sys

print('S9135_test' in sys.modules)
del sys.modules['S9135_test']
print('S9135_test' in sys.modules)

import S9135_test
print(id(sys.modules['S9135_test']))
print('S9135_test' in globals())
print(id(S9135_test))
S9135_test.print_values()

print(id(S9135_test), id(sys.modules['S9135_test']))

create_module_file('S9135_test', k1=10, k2='python', k3='cheese', k4='parrots')

import importlib

importlib.reload(S9135_test)
print(id(S9135_test))
print(id(sys.modules['S9135_test']))

S9135_test.print_values()

create_module_file('S9135_test2', k1='python')

from S9135_test2 import print_values

print('S9135_test2' in globals())
print('S9135_test2' in sys.modules)

print_values()

create_module_file('S9135_test2', k1='python', k2='cheese')

importlib.reload(sys.modules['S9135_test2'])

print_values()

from S9135_test2 import print_values

print_values = sys.modules['S9135_test2'].print_values

print_values()