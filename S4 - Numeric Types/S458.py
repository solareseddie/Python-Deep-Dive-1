"""
Boolean Operators and Truth Values
Normally defined to operate on and return Boolean values
But every object in Python has a truth value (truthiness); bool(x) and bool(Y)
Can just write X and Y or X or Y; Boolean is NOT returned

Definition of or in Python
X or Y: If X is truthy, returns X else Y

X   Y   Rule                        Result
------------------------------------------
0   0   X is False, so return Y     0
0   1   X is False, so return Y     1
1   0   X is True, so return X      1
1   1   X is True, so return X      1

Same as the truth table for boolean values; never looked at value of Y
If X is truthy, return X, else evaluate Y and return it (short-circuit)

Definition of and in Python
X and Y: If X is falsy, returns X else Y

X   Y   Rule                        Result
------------------------------------------
0   0   X is False, so return X     0
0   1   X is False, so return Y     0
1   0   X is True, so return Y      0
1   1   X is True, so return Y      1

If X is falsy, returns X, else evaluates Y and returns it

Consequence: or
X or Y: If X is truthy, return X, else evaluate Y and return it (short-circuit)

X       Y         X or Y
--------------------------
None    'N/A'    'N/A'
''      'N/A'    'N/A'
'hello' 'N/A'    'hello'

i.e. a will either be string or 'N/A' if s is None or an empty string

Ex/ a = s1 or s2 or s3 or 'N/A'
In this case, a will be equal to the first truthy value (left to right)
Guaranteed to have value since 'N/A' is truthy

Ex/ integer a that cannot be zero, if zero set to 1
a = a or 1

Consequence: and
X and Y: If X is falsy, returns X, else evaluates Y and returns it

X       Y         X or Y
--------------------------
10      20/X      2
0       20/X      0

x = a and total/a
a = 10 -> x = 10 and total / 10 -> total / 10
a = 0 -> x = 0 and total / 0 -> 0

Ex/ sum, n: sometimes n is non-zero and sometimes it is
avg = n and sum/n

Ex/ Return first character of string s or empty if None/empty
if s:
    return s[0]
else:
    return ''

return s and s[0] (Doesn't handle None case)
return (s and s[0]) or ''

The Boolean not
not is built in function that returns Boolean value
not x -> True if x is falsy
not x -> False if x is truthy
not [] -> True
not [1, 2] -> False
not None -> True
"""