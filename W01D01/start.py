# This is a comment
"""
This is a docstring
helpful for documentation
you can provide inputs and outputs types
for someone to understand your code
"""

# Data Science -> Python + Pandas 1.0 + Numpy + spacy
# Data Engineering -> Python + Pandas 2.0
# AI Engineering -> Python + Langsmith

# Run a code using python interpreter:-
# right click on python file that you want to run and click Run.

print("Hello World!")

# Basics to understand Syntax of Python:-
# Indentation
# Comments
# variables(case sensitivity) & data type

# Variable
# A variable is a name that refers to a value stored in memory.
# Python needs no type declaration: the type comes from the value
# you assign.

# Rules to create a variable name:-
# 1. you can only start a variable name with alphabet or underscore
# Not Allowed:- 2_student_name = 'deep', @student_name = 'ramesh'
# 2. snake case (Standard) small case words joined with underscores
# 3. No space (Not allowed _student name = 'deep')
# 4. No reserved words (if, for, while, class, True, etc)

student_name = "Vithya"
roll_no = 23

_student_name = 'deep'
print(_student_name)

school_of_student = 'APS'

# Built in Data Types
# 1. int : whole numbers like 43, -78, 2, etc
# 2. float: decimal numbers like 3.14, -0.6, etc
# 3. str: sequence of character (text) like "python", "vithya", etc
# 4. bool: True or False
# 5. None: Absence of value
# 6. list: [] brackets, ordered, indexing, modify data (mutable)

fruits_basket = ['mango', 'kiwi', 'apple', 'banana']
#                   0        1       2        3
print(fruits_basket[2])

mix_home_data = [True, False, 'mango', 45, 78.34, None]
#                 0      1       2     3    4      5
print(mix_home_data[5])

print(type(mix_home_data))

print(mix_home_data[0])

mix_home_data[0] = 'kiwi'

print(mix_home_data)

# 7. tuple : very similar to list but it is immutable (you can not modify)
# () round brackets

fruits_basket = ('mango', 'kiwi', 'apple', 'banana')
#                  0        1        2         3
print('tuple result', fruits_basket[2])

mix_home_data = (True, False, 'mango', 45, 78.34, None)

print(type(mix_home_data))

# mix_home_data[0] = 'kiwi'

# 8. set : unordered unique items
# {}

fruits = ['kiwi', 'apple', 'kiwi', 'apple', 'mango', 'orange', 'banana']

# type casting: convert 1 form to other

fruits_set = set(fruits)

print("fruits_set", fruits_set)

fruits_list = list(fruits_set)

print("fruits_list", fruits_list)

set_of_numbers = {45, 67, 89}

# 9. dict are key:value pairs

student_data = {'name': "Ramesh",
                'roll_no': 45,
                'rank': 2,
                'class': 8,
                'attendance_complete': True}

# data_output = student_data.get('name')
#
# print("data_output", data_output)

# data_output = student_data.get('attendance_complete')
#
# print("data_output", data_output)

data_output = student_data['name']

print("data_output", data_output)

# with student_data['name']
# if name is not present as key, it will throw error

# error:-
# data_output = student_data['age']
#
# print("data_output", data_output)

# no error:-
data_output = student_data.get('age')

print("data_output", data_output)

