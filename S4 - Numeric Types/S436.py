# Float class is Python's default class for real numbers (C double type IEEE 754; binary 64); decimal has some disadvantages
# Floats use a fixed number of bytes (8 bytes - 64 bits) and has some overhead too
# 64 bits: sign (1 bit), exponent E (11 bits) [-1022 to 1023], significant digits (52 bits) [15-17]
# Significant digits are all digits except leading and trailing zeroes; 1.2345, 1234.5, 1234500000, 0.0000012345, 12345E10 (all 5 sigfigs)
# 0.75 -> 7/10 + 5/100 -> 7E-1 + 5E-2 (2 sigfigs)
# 0.256 -> 2/10 + 5/100 + 6/1000 -> 2E-1 + 5E-2 + 6E-3 (3 sigfigs)
# 123.4 -> 1E10 + 2E1 + 3E0 + 4E-1 (4 sigfigs)
# In General d = (-1)^(sign) SUM_(i = -m)^(n) d_i x 10^i
# Some numbers are not represented by finite terms: pi, sqrt(2), 1/3, ..
# Binary: (0.11)_2 = (1/2 + 1/4)_10 = (1E-1 + 1E-2)_10
# (0.1101)_2 = (1/2 + 1/4 + 0/8 + 1/16) = (0.5 + 0.25 + 0.0625)_10 = (1E-1 + 1E-2 + 0E-3 + 1E-4)_10
# In General: d = (-1)^(sign) SUM_(i = -m)^(n) d_i x 10^i
# In binary 0.1 = 1/10 = (0.0001100110011...)_2 same problem as base 10
# = 0/2 + 0/4 + 0/8 + 1/16 + 1/32 + ... = 1/16 + 1/32 + 1/256 + ... = 0.0625 + 1/32 + ... = 0.097375 + 1/256 + ...
# Some numbers do have a finite decimal representation do not have a finite binary representation and vice versa
# Finite representations have exact float representations; infinite representations have approximate representations
