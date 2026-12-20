# dict -> key:value pairs
# access data faster

dict_of_items = {'python': 3, 'numpy': 4, 'pandas': 2}

print(f"dict_of_items = {dict_of_items}")

print(type(dict_of_items))

print(type(dict_of_items) == dict)

# Keys: unique

dict_of_items = {'python': 3, 'numpy': 4, 'pandas': 2,
                 'python': 5}
print(f"dict_of_items = {dict_of_items}")

# Keys: Immutable
# keys are hashed and stored in memory so that they can be accessed faster


# new_dict = {[1, 2, 3]: "python"}
#
# print(new_dict)

new_dict2 = {(1, 2): 'python', (3, 4): 'java'}

print(new_dict2)

value_of_1_and_2 = new_dict2.get((1, 2))
print(f"value_of_1_and_2 = {value_of_1_and_2}")

# Values can be anything

new_dict3 = {'python': [1, 2, 3],
             'java': {'version': 8, 'recommended': True}
             }

print(f"new_dict3 = {new_dict3}")

#  modify a dict

new_dict4 = {'mango': 10, 'orange': 5}

new_dict4['mango'] = 50

print(f"new_dict4 = {new_dict4}")
