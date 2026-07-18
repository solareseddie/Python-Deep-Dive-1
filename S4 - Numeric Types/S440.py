# Float -> Integer (data loss); different ways to configure the data loss
# 10.4 -> 10? 11? 15? 0?; depends on the question you're answering
# Truncation, Floor, Ceiling, Rounding -> Data Loss in all Cases
# Truncation: simply returns integer portion of number; ignores everything after decimal point
# Ex/ import math math.trunc(10.4) -> 10
# The Python int constructor will accept a float and uses truncation when casting a float to an int
# Floor: the largest integer that is less than or equal to the number
# floor(x) = max{i in Z | i <= x}
# floor(10.4) -> 10 & floor(-10.4) -> -11 (Careful with negatives)
# For positive numbers floor() == trunc()
# Recall floor division in integer division // where n = d * (n // d) + (n % d)
# a // b == floor(a / b)
# Ex/ import math math.floor(10.4) -> 10
# Ceiling: smallest integer greater than or equal to the number
# ceil(x) = min{i in Z | i >= x}
# ceil(10.4) -> 11 * ceil(-10.4) -> -10
