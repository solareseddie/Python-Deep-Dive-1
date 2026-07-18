"""
Namespace Packages
What are Implicit Namespace Packages?
Namespace packages are package-like
- directories
    - may contain modules
    - may contain nested regular packages
    - may contain nested namespace packages
    - but cannot contain __init__.py
These directories are implicitly made into these special types of packages (PEP 420)

Mechanics

utils/
    validators/
        booleans.py
        date.py
        json/
            __init__.py
            serializers.py
            validators.py

utils/ does not contain __init__.py              -> namespace package
validators/ does not contain __init__.py         -> namespace package
boolean.py is a file with a .py extenstion       -> module
json/ contains __init__.py                       -> regular package
serializers.py is file with a .py extenstion     -> module

Regular vs Namespace Package
Regular Package                             Namespace Package
-------------------------------------------------------------------------
type -> module                              type -> module
__init__.py -> yes                          __init__.py -> no
__file__ -> package __init__                __file__ -> not set
paths -> breaks if parent dir change        paths -> dynamic computation so ok
         and abs imports are used                    if parent dir changes
                                                     (import statements will need to be
                                                     modified still)
single package lives in single directory    single packages can live in multiple (non-nested) dir
                                            parts of namespace may live in zip file

Example/

app/
    utils/
        validators/
            boolean.py
    common/
        __init__.py
        validators/
            boolean.py

            utils                           common
            -------------------------------------------------
type        module                          module
__name__    utils                           common
__repr__()  <module utils (namespace)>      <module common from '..app/common'>
__path__    _Namespace(['.../app/utils'])   ['.../app/utils']
__file__    not set                         .../app/common/__init__.py
__package__ utils                           common
validators  utils.validators                common.validators

Import Examples

utils/
    validators/
        boolean.py
        date.py
        json/
            __init__.py
            serializers.py
            validators.py

import utils.validators.boolean
from utils.validators import date
import utils.validators.json.serializers

First familiarize yourself with regular packages
Once you are comfortable with them, check out namespace packages if you want
PEP 420 - starting point
"""