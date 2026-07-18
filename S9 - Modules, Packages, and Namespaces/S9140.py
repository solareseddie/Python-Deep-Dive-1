"""
Why Packages?
Code organization and ease of use
Ex/ You have 50 different functions and classes in your program

api.py                                          (single file)
-----------------------------------------------------------------------
connect                 User
execute_no_result       UserProfile
execute_single_row      Users
execute_multi_row
                        BlogPost
normalize_string        BlogPosts
covert_str_to_bool
format_iso_date         RouteTable
current_time_utc        ....

authenticate
validate_token
get_permissions
authorize_endpoint


in one file?
Start with Modules

api/
    api.py
    dbutilities.py
    jsonutilities.py
    typeconversions.py
    validations.py
    authentication.py
    authorization.py
    users.py
    blogposts.py
    logging.py
    unittests.py

better...
but still unwieldy - everythjing at the top level and too many imports

imoprt dbutilities
import jsonutilities
import typeconversions
import validations
...

certain modules could be broken down further

dbutilities -> connections, queries
users -> User, Users, UserProfile

certain modules belong "together"

authentication, authorization -> security

So, Packages...

api/
    utilties/
        __init__.py
        database/
            __init__.py
            connections.py
            queries.py
        json/
            __init__.py
            encoders.py
            decoders.py
        security/
            __init__.py
            authentication.py
            authorization.py
        models/
            __init__.py
            users/
                __init__.py
                user.py
                userprofile.py

Another Use Case
You have a module that implements 2 functions/classes for users of the module
These 2 objects require 20 different helper functions and 2 additional helper classes

From module developer's perspective:
- much easier to break code down into multiple modules
From module user's perspective:
- they just want a single import for the function and the class
- should look like a single module

Module Developer's Perspective

mylib/
    __init__.py
    submod1.py      <---- function to be exported to user lives here
    submod2.py
    subpack1
        __init__.py
        pack1mod1.py
        pack1mod2.py     <---- class to be exported to user lives here

User should not have to write:
from mylib.submod1 import my_func
from mylib.subpack1.pack1mod2 import MyClass

Much easier for user if they could write

from mylib import my_func, MyClass

or

import mylib

mylib.my_func()
mylib.MyClass()

Using __init__.py
We can use packages __init__.py code to export (expose) just what's needed by our users

# mylib.__init__.py

from mylib.submod1 import my_func
from mylib.subpack1.pack1mod2 import MyClass

Users uses it this way:

import mylib

mylib.my_func()
mylib.MyClass()

So why Packages?
- Ability to break code up into smaller chunks, makes our code:
- easier to write, easier to test and debug, easier to read/understand, easier to document
Just like books are broken down into chapters, paragraphs, sections...
But they can be stitched together and hide inner implementation from users
"""