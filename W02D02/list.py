#List
# hetro: diff type of data types in it
# ordered

list_of_items = ['apple', 'mango', 12, 34, None, True, False, {"python": 3},
                 (45, 67), {100, 200, 300}, 56.23, 200.34]

# indexing: every item have an integral position
# print(list_of_items[1])

# slicing: take a part of the list using the index positions
# print(list_of_items[0:4])

# allows duplicates

# functions: append, extend, sort, len

# Question: Filter out the items from the above list such that we include
# str and dicts and give me a new list


# def filter_out_str_and_dicts(data_list):
#     new_list = []
#     for item in data_list:
#         if type(item) in [str, dict]:
#             new_list.append(item)
#     return new_list
#
#
# result = filter_out_str_and_dicts(list_of_items)
# print(f'result = {result}')


x = ['apple', 'mango', 'banana']
y = ['kiwi', 'orange']
# x + y
# ['apple', 'mango', 'banana', 'kiwi', 'orange']
# x.extend(y)
# x
# ['apple', 'mango', 'banana', 'kiwi', 'orange']

z = x + y
print(f'z = {z}')
z.sort()
print(f'sorted z {z}')

print(f"length of x = {len(x)}")
print(f"length of list_of_items = {len(list_of_items)}")

list_of_items[0] = 'Orange'

print(f"list_of_items = {list_of_items}")
