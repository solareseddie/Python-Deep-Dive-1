"""
Boolean Operators: not, and, or

        not X   X and Y X or Y
0 0     1       0       0
0 1     1       0       1
1 0     0       0       1
1 1     0       1       1

_/ _    open switches False
___     closed switches True

 switches in parallel represent or -=-
 switches in series represent and ----

 Commutativity
 A or B == B or A
 A and B == B and A
 Distributivity
 A and (B or C) == (A and B) or (A and C)
 A or (B and C) == (A or B) and (A or C)
 Associativity
 A or (B or C) == (A or B) or C
 A or B or C & A and B and C (unambiguous)

 Left-to-Right evaluation

 De Morgan's Theorem
 not(A or B) == (not A) and (not B)
 not(A and B) == (not A) or (not B)

 Miscellaneous
 not(x < y) == x >= y
 not(x <= y) == x > y
 not(not A) == A

 Operator Precedence (highest to lowest precedence)
 ()
 < > <= >= == != in is
 not
 and
 or

 Ex/ True or True and False == True or False == True
 Ex/ (True or True) and False == True and False == False

 When in doubt use parenthesis for human readability
 Ex/ a < b or a > c and not x or y (<, >, not, and, or)

 Short-Circuit Evaluation
 X or Y: Short circuit if X is True without evaluating Y
 X and Y: Short circuit if X is False without evaluating Y

 Ex/ Data feed of stock symbols and some financial data; monitor feed and look for specific stock symbol and price; getting price costs resources

 if symbol in watch_list:
    if price(symbol) > threshold:
        # do something

 if symbol in watch_list and price(symbol) > threshold:
    # do something

 Short-circuiting because second part of and statement doesn't run if symbol not in watch list

 Ex/ name in string returned from nullable text field or empty string or character; want to perform action if first character is digit (0-9)

 if name[0] in string.digits
    # do something

 will break if None or empty string, not indexable so error

 if name and name[0] in string.digits:
    # do something

 if name falsy then name[0] does not get evaluated
"""