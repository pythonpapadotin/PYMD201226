
# function definition
# generic in nature so that everyone can call them
# DRY PRINCIPLE: DO NOT REPEAT YOURSELF : CHANGE MANAGEMENT IS EASY
# def is a python keyword to tell that its a function
# get_total_marks is the name of the function which can change
# marks_dict is 1 argument which is like input to the function
# we can have multiple arguments
# return python keyword which is basically output of the function and is
# returned/given to whoever calls this function.

def get_total_marks(marks_dict):
    total = 0
    for subj, marks in marks_dict.items():
        total = total + marks

    return total


marks_of_raja_rao = {'english': 89, 'maths': 99, 'science': 80}

result = get_total_marks(marks_of_raja_rao)  # calling the function with raja

print('total of raja rao is = ', result)

marks_of_praveen = {'english': 88, 'maths': 100, 'science': 70}

result = get_total_marks(marks_of_praveen)  # calling the function with praveen

print('total of praveen is = ', result)
