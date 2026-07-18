#help(complex)

a = complex(1, 2)
b = 1 + 2j
print(a == b)
print(a.real, type(a.real))
print(a.imag, type(a.imag))
print(a.conjugate())

a = 1 + 2j
b = 10 + 8j
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a ** 2)
# print(a // 2)
# print(a % 2)
# print(divmod(a, b))
print()

a = 0.1j
print(format(a.imag, '.25f'))
print(a + a + a == 0.3j)
print(format((a + a + a).imag, '.25f'))
print(format((0.3j).imag, '.25f'))
print()

import math
import cmath

print(math.sqrt(2))
print(math.pi)
print(cmath.pi)
print(type(cmath.pi))

a = 1 + 2j
# print(math.sqrt(a))
print(cmath.sqrt(a))
print()

a = 1 + 1j
print(cmath.phase(a))
print(cmath.pi/4)
print(abs(a))
print()

print(cmath.rect(math.sqrt(2), math.pi/4))
print()

# e^i*PI + 1 = 0
LHS = cmath.exp(complex(0, math.pi)) + 1
print(LHS)

print(cmath.isclose(LHS, 0))
# help(cmath.isclose)
print(cmath.isclose(LHS, 0, abs_tol=1e-8))