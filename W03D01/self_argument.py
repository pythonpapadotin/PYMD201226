# self argument
# self is just a variable name that everyone in python community
# have agreed to use. You can use other names/variables as well (NOT RECOMMENDED)

# self points to the object

# when you say self.name you're basically accessing or writing the attr name
# in the object's location/memory

class StudentRegistrationForm:
    def __init__(self, name):
        print(id(self))
        self.name = name


obj1 = StudentRegistrationForm('Ram')

print(id(obj1))

obj2 = StudentRegistrationForm('Lincon')

print(id(obj2))

