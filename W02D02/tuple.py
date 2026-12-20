# Tuple
# hetro items
# ordered
# allow duplicates

tuple_of_items = ('apple', 'mango', 12, 34, None, True, False, {"python": 3},
                 (45, 67), {100, 200, 300}, 56.23, 200.34)

print(f"tuple_of_items = {tuple_of_items}")

# indexing
print(tuple_of_items[0])

print(type(tuple_of_items))

# slicing
print(tuple_of_items[0: 5])

# MAJOR PROPERTY OF TUPLE - Immutable
# item assignment/modifying a tuple
# NO

# tuple_of_items[0] = 'Orange'

# No append, extend kind of functions in tuples as they are immutable

print(len(tuple_of_items))
