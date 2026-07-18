"""
Import Variants and Common Misconceptions

#module1.py
import math

is math in sys.modules?
- if not, load it and insert ref

-------------------
sys.modules
math    <module object>

-------------------

add symbol math to module1's global namespace  referencing the same object

-------------------
module1.globals()
math    <module object>

-------------------
math symbol in namespace

(if math symbol already exists in module1's namespace, replace reference)

import math as r_math

is math in sys.modules?
- if not, load it and insert ref

-------------------
sys.modules
math    <module object>

-------------------

add symbol r_math to module1's global namespace  referencing the same object

-------------------
module1.globals()
r_math    <module object>

-------------------
r_math symbol in namespace
math symbol not in namespace

(if r_math symbol already exists in module1's namespace, replace reference)

from math import sqrt

is math in sys.modules?
- if not, load it and insert ref

-------------------
sys.modules
math    <module object>

-------------------

add symbol sqrt to module1's global namespace  referencing math.sqrt

-------------------
module1.globals()
r_math    <math.sqrt object>

-------------------
math symbol not in namespace

(if sqrt symbol already exists in module1's namespace, replace reference)

from math import sqrt as r_sqrt

is math in sys.modules?
- if not, load it and insert ref

-------------------
sys.modules
math    <module object>

-------------------

add symbol r_sqrt to module1's global namespace referencing math.sqrt

-------------------
module1.globals()
r_sqrt    <math.sqrt object>

-------------------
math symbol not in namespace

(if r_sqrt symbol already exists in module1's namespace, replace reference)

from math import *

is math in sys.modules?
- if not, load it and insert ref

-------------------
sys.modules
math    <module object>

-------------------

add "all" symbols to module1's global namespace
what "all" means can be defined by module being imported

-------------------
module1.globals()
pi      <math.sqrt object>
sin     <math.sin object>
sqrt    <math.sqrt object>
...many more
-------------------
math symbol not in namespace

(if any symbols already exists in module1's namespace, replace their reference)

Commonality
In every case the math module was loaded into memory and referenced in sys.modules
- Running: from math import sqrt
- did not "partially" load math
- it only affected what symbols were placed in module1's namespace
Things may be different with packages, but for simple modules this is the behavior

Why from <module> import * can lead to bugs

from cmath import *

-------------------
module1.globals()
sqrt    <cmath.sqrt>
...many more
-------------------

from math import *

-------------------
module1.globals()
sqrt    <math.sqrt>
...many more
-------------------

sqrt is now the math sqrt function not the cmath sqrt function

Efficiency
What's more efficient?
- import math
- from math import sqrt

importing -> same amount of work
calling -> math.sqrt(2) vs sqrt(2)

The first needs to find the sqrt symbol in math's namespace by looking it up in our namespace then looks up sqrt function
The second sqrt already exists in our namespace so one less lookup, but it's just a dictionary lookup which is fast

"""