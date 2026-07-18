# Complex Numbers
# Complex class
# Constructor: complex(x, y) x is Real and y is Imaginary // Literals x + yJ or x + yj
# a = complex(1, 2) = 1 + 2j; a == b -> True
# x and y stored as floats
# .real -> returns real part; .imag -> returns imaginary part; .conjugate() -> returns complex conjugate
# Standard arithmentic operators work as expected with complex numbes (+ , -, /. *, **)
# // and % operators are not supported
# Other operations
# The == and != operators are supported; but same issues as floats
# Comparison operators <, >, <=, >= not supported
# Functions in the math module will not work
# Use the cmath module instead: exp, log, trigs/inverse trigs, hyperbolics/inverse, polar/rect conversions, isclose
# Rectangular to Polar
# r is the radius, and phi is angle
# import cmath; cmath.phase(x) returns phase phi of complex number and between [-PI, PI]; abs(x) will return magnitude r
# Ex/ a = -1 + 0j; cmath.phase(a) -> PI & abs(a) -> 1
# Ex/ a = 1 + 1j; cmath.phase(a) -> PI/4 & abs(a) -> sqrt(2)
# Polar to Rectangular
# cmath.rect(r, phi) returns complex number in polar coordinates; r must be a regular number
# cmath.rect(math.sqrt(2), math.PI/4) -> 1 + 1j (check floats exactness)
# Euler's Identity: e^(i*PI) + 1 = 0
# cmath.exp(cmath.pi * 1j) + 1 -> 1E-16j (NOT exactly zero due to floats)
# Next best thing is to use isclose
# cmath.isclose(cmath.exp(cmath.pi*1j + 1, 0, abs_tol=0.0001) -> True (Need to specify abs_tol or False)
