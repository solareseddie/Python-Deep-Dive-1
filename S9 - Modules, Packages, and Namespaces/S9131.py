"""
Importing Modules
When we run a statement such as

import fractions

what is Python actually doing?

The first thing to note is that Python is doing the import at run time, i.e. while your code is actually running.
This is different from traditional compiled languages such as C where modules are compiled and linked at compile time.
In both cases though, the system needs to know where those code files exist.
Python uses a relatively complex system of how to find and load modules. I'm not going to attempt to describe in detail but take a brief look at main points

The sys module has a few properties that define where Python is going to look for modules (either built-in or standard library as well as our own 3rd party)

import sys

Where is Python installed?

sys.prefix
'D:\\Users\\fbapt\\Anaconda3\\envs\\deepdive'

Where are the compiled C binaries located?

sys.exec_prefix
'D:\\Users\\fbapt\\Anaconda3\\envs\\deepdive'

These two properties are how virtual environments are basically able to work with different environments.
Python is installed to a different set of directories, and these prefixes are manipulated to reflect the current Python location.

Where does Python look for imports?

sys.path
['',
'D:\\Users\\fbapt\\Anaconda3\\envs\\deepdive\\python36.zip',
'D:\\Users\\fbapt\\Anaconda3\\envs\\deepdive\\DLLs',
'D:\\Users\\fbapt\\Anaconda3\\envs\\deepdive\\lib',
'D:\\Users\\fbapt\\Anaconda3\\envs\\deepdive',
'D:\\Users\\fbapt\\Anaconda3\\envs\\deepdive\\lib\\site-packages',
'D:\\Users\\fbapt\\Anaconda3\\envs\\deepdive\\lib\\site-packages\\setuptools-27.2.0-py3.6.egg',
'D:\\Users\\fbapt\\Anaconda3\\envs\\deepdive\\lib\\site-packages\\IPython\\extensions,',
'D:\\Users\\fbapt\\.ipython']

Basically when we import a module, Python will search for the module in the paths contained in sys.path.
If it does not find the module in one of those paths, the import will fail.
So if you ever run into a problem where Python is not able to import a module or package, you should check this first to make sure your module/package is in that list.

At a high level, thi sis how Python imports a module from file:
- checks the sys.modules cache to see if the module has already been imported - if so it simply uses the reference in there, otherwise:
- creates a new module object (types.ModuleType)
- loads the source code from file
- adds an entry to sys.modules with name as keyu and the newly created
- compiles and executes the source code

One thing that's really to important to notw is that when a module is imported, the module code is executed
Let's switch over to PyCharm (or your favorite IDE, which may be VI/emacs and the command line). All teh files are included in the lecture resources or my github repository

Example 1
This example shows that when we import a modulem the module code is actually executed.
Furthermore, the module now has its own namespace that can be seen in __dict__.

Example 2
In this example, we can see that when we import a module, Python first looks for it in the sys.modules.
To make the point, we put a key/value pair in sys.modules ourselves, and then import it.
In fact we put a ufnction in there instead of a module, and import that.
Please DO NOT try this, I'm just making the point that import will first look in the cache and immediately just return the object if the name is found, basically if we had written:

module = sys.modules['module']

import test

See, it got the "module" from sys...

test

test()

Example 3a
In this example we look at a simplified view of how Python imports a module.
We use two built-in functions, compile and exec.
The compile function compiles sources (e.g. text) into a code object
The exec function is used to execute a code object. Optionally we can specify what dictionary should be used to store global symbols.

In our case we are going to want to use our module's __dict__.

Example 3b
This is essentially the same as example 3a, except we make our importer into a function and use it to show how we technically should look for a cached version of the module first.
"""

import sys

sys.modules['test'] = lambda: 'Testing module caching'

import test

print(test)
print(test())