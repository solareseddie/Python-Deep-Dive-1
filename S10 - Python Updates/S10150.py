# Underscores in Numeric Literals

from sys import version_info

print(version_info)

print(10000000)
print(10_000_000)

print(0x_FF_FFFF)
print(0xFFFFFF)
print(0x_F_F_F_F_F_F)

print(1_0_0_0.54_32_1)

# print(_10_000)
# print(10_000_)
# print(10__000)

print('{:_}'.format(100000000))
print('{:_X}'.format(16777215))

print(int('FF_FFFF', 16))
print(int('0b_1_0000_0000', 2))