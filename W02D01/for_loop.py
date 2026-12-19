# list(range(1, 10))
# [1, 2, 3, 4, 5, 6, 7, 8, 9]

# for i in range(1, 10):
#     print(i)
#     print('Mango' + str(i))

#
# list_of_fruits = ['apple', 'mango', 'banana', 'orange']
#
# for fruit in list_of_fruits:
#     print(fruit)

# marks = {
#     'english': 89,
#     'maths': 99,
#     'science': 80
# }
#
# for key in marks:
#     print(key)
#     print(marks.get(key))

# print('marks.items()', marks.items())
# [('english', 89), ('maths', 99), ('science', 80)]
#
# result = [('english', 89), ('maths', 99), ('science', 80)]
#
# for item in result:
#     print(item)
#     print(type(item))

# tuple unpacking

# x, y = ('mango', 'orange')
#
# print(x)
# print(y)
#
# x, y, z = (34, 100, 200)
#
# print("x", x)
# print("y", y)
# print("z", z)

marks = {
    'english': 89,
    'maths': 99,
    'science': 80
}

for key, value in marks.items():
    print('key', key)
    print('value', value)

# tuple_of_numbers = ((1, 2), (3, 4))
#
# for item1, item2 in tuple_of_numbers:
#     print('item1', item1)
#     print('item2', item2)
