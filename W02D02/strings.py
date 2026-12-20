# strings
# sequence of characters alpha, numeric, special chars

# single quotes 'I am string'
# double quotes "I am string"
# triple quotes '''I am also string'''
# triple using double """I am also a string  btw"""

# the way to define a string does not change any property of the string.

x = "you're a good boy!"

y = 'You are a "good" boy'

print(f"x is {x}")

print(f"y is {y}")

name = 'PRAVEEN KUMAR'

result = name.lower()

print(f"result is {result}")

result = name.capitalize()

print(f"result is {result}")

result = name.title()

print(f"result is {result}")

sentence = 'we love python as we can do a lot of things with it'

split_result = sentence.split(" ")
print(f'split_result = {split_result}')
