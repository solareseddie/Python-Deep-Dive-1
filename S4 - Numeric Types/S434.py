# Fractions of integer numbers; finite number of digits after the decimal is also rational
# Fraction class used to represent the rational numbers; Fractions automatically reduced/simplified
# Constructors: Fraction(numerator=0, denominator=1); Fraction(other_fraction); Fraction(float); Fraction(decimal); Fraction(string)
# Standard operators supported: +, -, *, / and result in fractions as well

from fractions import Fraction

# x = Fraction(3, 4)
# y = Fraction(22, 7)
# print(x, y)
# print(Fraction('10'))
# print(Fraction(1, 8))
# print(Fraction('22/7'))

# x.numerator and x.denominator returns numerator and denominator
# float objects have finite precision; any float can be written as a fraction

import math

# print(Fraction(math.pi))
# print(Fraction(math.sqrt(2)))

# Irrational numbers are approximated as fractions since they are floats
# Converting a float to a Fraction has a caveat

# print(Fraction(0.125))
# print(Fraction(0.3))

# Given a fraction object we can find an approximate equivalent fraction with a constrained denominator
# Finds the closest rational number (which can be equal) but denominator will not exceed denominator
# limit_denominator(max_denominator=1000000))

x = Fraction(math.pi)
print(x.limit_denominator(10))
print(x.limit_denominator(100))
print(x.limit_denominator(500))