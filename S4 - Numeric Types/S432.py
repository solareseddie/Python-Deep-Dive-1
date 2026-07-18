# Integer is an object and instance of an int class
# Constructor Type 1 Ex/ a = int(10), a = int(-10); a = int(10.9) -> 10 (truncates); a = int(True) -> 1; a = int(False) -> 0
# Constructor Type 2 Ex/ a = int("10") -> 10; a = int("123") -> (123)_10
# Can provide optional parameter base which can be: 2 <= base <= 36; default = 10; int("1010", 2) = int("1010", base=2) -> (10)_10
# int("A12F", base=16) = int("a12f", 16) -> (41263)_10 NOT CASE SENSITIVE
# int("B", 11) ValueError due to base 11 only containing 0-9 and A
# Reverse: bin(10) = '0b1010' pre-fix 0b as binary number; oct(10) -> '0o12'; hex(10) -> '0xa'
# Pre-fixes help document the base of the number: int('0xA', 16) -> (10)_10
# a = 0b1010 = 0o12 = 0xA -> 10
# Custom Code needed for bases other than 2 (bin), 8 (oct), 16 (hex)
# n = (n // b) * b + n % b (n = number, b = base)
# n = 232, b = 5
# 232 = (232 // 5) * 5 + 232 % 5 = [46 * 5^1] + [2 * 5^0]
# 46 is too big so repeat
# [[46 // 5) * 5 + 46 % 5] * 5^1 + [2 * 5^0]
# [(9 X 5 + 1) * 5^1] + [2 * 5^0]
# [9 X 5^2] + [1 * 5^1] + [2 * 5^0]
# 9 is too big so repeat
# [1 x 5^3] + [4 x 5^2] + [1 * 5^1] + [2 * 5^0]
#    DIV      3rd MOD     2nd MOD     1st MOD
# [0 x 5^4] + [1 x 5^3] + [4 x 5^2] + [1 * 5^1] + [2 * 5^0]
#    DIV       4th MOD     3rd MOD     2nd MOD     1st MOD
# Base Change Algorithm
# n = base-10 number (>=0) & b = base (>=2)
# raise exception for values negative or base smaller than 2
# if n == 0: return [0]
# digits = []
# while n > 0:
#   m = n % b
#   n = n // b
#   digits.insert(0, m)
# Returns digits but have to encode things with letters for digits higher than 9, and assign characters
# Encodings
# Typically use 0-9 and A-Z but don't have to use letters or digits, just need a map from single character to number
# 0 -> 0, 9 -> 9, 10 -> A, 36 -> Z (can use lowercase letters as well for additional 26 and 62 base)
# Python uses 0-9 and A-Z (Case Insensitive) so base <= 36
# Can use a string for ordinal position
# encoding = map[digits[0]] + map[digits[1]] + ...
# Encoding Algorithm
# digits = [ ... ]
# map = '..'
# encoding = ''
# for d in digits:
#   encoding += map[d]
# or encoding = ''.join([map[d] for d in digits]) (MORE EFFICIENT)