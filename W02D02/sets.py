# sets
# NO DUPLICATES
# THEY ARE SIMILAR TO KEYS OF DICT

x = {'mango', 'orange', 'python', 'mango'}


print(type(x))

print(type(x) == set)

# Keys are immutable

# x = {'python', [1, 2, 3]}

# print(x)


a = {1, 2, 3}
b = {3, 4, 5}

print(f"a.union(b)= {a.union(b)}")

print(f"a.intersection(b)= {a.intersection(b)}")

a.add(500)

a.add('mango')

a.add(-67)

print(f"final a after adding few things = {a}")
