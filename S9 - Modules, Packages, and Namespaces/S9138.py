"""
Packages
Packages are modules (modules not necessarily packages)
They can contain
- modules
- packages (sub-packages)
If a module is a package, it must have a value set for __path__
After you have imported a module, you can see that a module is a package by inspecting __path__ attribute (empty -> module, non-empty -> package)

Packages and File Systems
Modules do not have to be entities in a file system (loaders, finders)
Packages do not have to be entities in a file system either
Typically they are - just as typically modules are file system entities
Packages represent a hierarchy of modules/packages

pack1.mod1
pack1.pack_1_1.mod1_1

dotted notation indicates the path hierarchy of modules/packages
and is usually found in __path__

Importing Nested Packages
If you have a statement in top-level program such as

import pack1.pack1_1.module1

The import system will perform the steps:
- imports pack1
- imports pack1_1
- imports pack1.pack1_1.module1
The sys.modules cache will contain entries for all three
The namespace where the import was run contains: pack1

File System Based Packages
Although modules and packages can be far more generic than file system based entities, it gets complicated!
If you're interested then see document PEP302; In this course will stick to file-based modules and packages

File Based Packages
-> package paths are created by using file system directories and files
Remember: a package is simply a module that can contain other modules/packages
On a file system we use directories for packages
The directory name becomes the package name
So where does the code go for the package (since it is a module)? __init__.py

__init__.py
To define a package in our filesystem we must:
- create a directory whos name will be the package name
- create a file called __init__.py inside that directory
That __init__.py file is what tells Python that the directory is a package as opposed to a standard directory
(if we don't have an __init__.py file then Python creates an implicit namespace package); discuss later

What happens when a file based package is imported?

app/
    pack1/
        __init__.py
        module1.py
        module2.py

import pack1

The code for pack1 is in __init__.py
That code is loaded, executed and cached in sys.modules with a key of pack1 (it's just a module)
The symbol pack1 is added to our namespace referencing the same object (it's just a module)
But it has a __path__ property -> file system directory path (absolute)
Also has a __file__ property -> file system path to __init__.py (absolute)

Nested Packages
Packages can contain modules as well as packages

app/
    pack1/
        __init__.py
        module1_1a.py
        module1b.py

        pack1_1/
            __init__.py
            module1_1a.py
            module1_1b.py

__file__, __path__, and __package__ Properties
Modules have a __file__ and __package__ properties
__file__ is the location of module code in the file system
__package__ is the package the module code is located in (an empty string if module is located in the application root)
If the module is also a package then it also has a __path__ property
__path__ is the location of the package (directory) in the file system

app/
    pack1/
        __init__.py             module.__file__ -> .../app/module.py
        module1_1a.py             module.__path__ -> not set
        module1b.py             module.__package__ -> ''

        pack1_1/
            __init__.py         pack1.__file__ -> .../app/pack1/__init__.py
            module1_1a.py       pack1.__path__ -> .../app/pack1
            module1_1b.py       pack1.__package__ -> pack1

                                pack1.module1a.__file__ -> .../app/pack1/module1_1a.py
                                pack1.module1a.__path__ -> not set
                                pack1.module1a.__package__ -> pack1

                                pack1.pack1_1.__file__ -> .../app/pack1/pack1_1/__init__.py
                                pack1.pack1_1.__path__ -> .../app/pack1/pack1_1/
                                pack1.pack1_1.__package__ -> pack1.pack1_1

                                pack1.pack1_1.module1_1a.__file__ -> .../app/pack1/pack1_1/module1_1a.py
                                pack1.pack1_1.module1_1a.__path__ -> not set
                                pack1.pack1_1.module1_1a.__package__ -> pack1.pack1_1

What gets loaded during the import phase?

import pack1.pack1_1.module1_1a

at the very least:
- pack1 is imported and added to sys.modules
- pack1_1 is imported and added to sys.modules
- module1_1a is imported and added to sys.modules
but modules can import other modules!
- pack1.__init__.py could import other modules/packages
- pack1_1.__init__.py could import other modules/packages
- module1_1a.__init__.py could import other modules/packages

Example/

app/
    pack1/
        __init__.py
        module1_1a.py
        module1b.py

        pack1_1/
            __init__.py
            module1_1a.py
            module1_1b.py

#pack1.__init__.py

import pack1.module1a
import pack1.module1b

import pack1.pack1_1.module1_1a
Just as before
- pack1 is imported and added to sys.modules
- pack1_1 is imported and added to sys.modules
- module1_1a is imported and added to sys.modules
But now also
- module1a is imported and added to sys.modules
- module1b is also imported and added to sys.modules

import pack1
- pack1 is imported and added to sys.modules
- module1a is imported and added to sys.modules
- module1b is imported and added to sys.modules

"""