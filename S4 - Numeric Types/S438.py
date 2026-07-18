# Weirdness and bugs with decimals and equalities; rounding will not solve the problem in general

print(round(0.1, 1) + round(0.1, 1) + round(0.1, 1) == round(0.3, 1))
print(round(0.1 + 0.1 + 0.1, 1) == round(0.3, 1))

# To test for equality for different floats two methods:
# Round both sides of equality to number of sigfigs; or use appropriate range (epsilon) deemed equal
# for some eps > 0, a = b iff |a - b| < eps; def is_equal(x, y, eps): return math.fabs(x-y) < eps
# Tweaked bny specifying size of difference of two numbers; or percentage of their size
# Smaller number and smaller tolerance; two numbers within x% of each other
# There are non-trivial issues with bot

x = 0.1 + 0.1 + 0.1
y = 0.3
print(format(x, '.20f'))
print(format(y, '.20f'))

a = 10000.1 + 10000.1 + 10000.1
b = 30000.3
print(format(a, '.20f'))
print(format(b, '.20f'))
print()

# Using an absolute tolerance abs_tol = 10E-15
# Then math.fabs(x - y) < abs_tol
# math.fabs(x - y) < abs_tol -> True
# math.fabs(a - b) < abs_tol -> False

x = 0.1 + 0.1 + 0.1
y = 0.3

a = 10000.1 + 10000.1 + 10000.1
b = 30000.3

# Use rel_tol = 0.001% = 1E-5; max allowed difference between two numbers relative to larger magnitude of two numbers
# tol = rel_tol * max(|x|, |y|); math.fabs(x - y) < tol
# math.fabs(x - y) < tol -> True
# math.fabs(a - b) < tol -> True

x = 0.0000000001
x = 0

# Using relative tolerance: rel_tol = 0.1%; tol = 1E-13
# math.fabs(x - y) < abs_tol -> False
# Using a relative tolerance technique doesn't work well for numbers close to zero
# So using absolute and relative tolerance in isolation makes it difficult to get a one size fits all solution
# We can combine both methods (abs & rel tol) and using the larger of the two tolerances
# tol = max(rel_tol * max_(|x|, |y|), abs_tol) PEP 485
# Math module has this built in for us: math.isclose(a, b, *, rel_tol=1E-09, abs_tol=0.0)
# Abs_tol is ditched because it defaults to zero
# Warning close to zero will have issues

x = 1000.00001
y = 1000.00002

a = 0.00001
b = 0.00002

# math.isclose(x, y) -> True
# math.isclose(a, b) -> False
# use math.isclose(a, b, abs_tol=1E-5)

x = 1000.01
y = 1000.02

# math.isclose(x, y, rel_tol=1e-5, abs_tol=1e-5) -> True

a = 0.01
b = 0.02

# math.isclose(x, y, rel_tol=1e-5, abs_tol=1e-5) -> False
# Don't use == to compare floating point numbers
