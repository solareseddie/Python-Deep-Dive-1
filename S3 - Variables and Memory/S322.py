def process(s):
    print('Initial s # = {0}'.format(id(s)))
    s = s + ' world'
    print('Final s # = {0}'.format(id(s)))


def modify_list(lst):
    print('Modified list # = {0}'.format(id(lst)))
    lst.append(100)
    print('After list # = {0}'.format(id(lst)))


def modify_tuple(t):
    print('Modified tuple # = {0}'.format(id(t)))
    t[0].append(100)
    print('After tuple # = {0}'.format(id(t)))


# my_var = 'hello'
# print('my_var # = {0}'.format(id(my_var)))
# process(my_var)
# print(my_var)
# print(id(my_var))
# print()

# my_list = [1, 2, 3]
# print(id(my_list))
# modify_list(my_list)
# print(my_list)
# print(id(my_list))
# print()

my_tuple = ([1, 2], 'a')
print(id(my_tuple))
modify_tuple(my_tuple)
print(my_tuple)
print(id(my_tuple))