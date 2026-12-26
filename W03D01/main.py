# Classes and objects
# Inheritance and polymorphism
# Encapsulation
# Class methods and static methods

# function in classes are known as methods
# self gets automatically passed, so need to pass it


class StudentRegistrationForm:
    def __init__(self, first_name, last_name, dob, gender):
        self.name = f"{first_name} {last_name}"
        self.date_of_birth = dob
        self.gender = gender

    def set_marks(self, marks):
        self.marks_of_student = marks

    def get_details(self):
        details = ""
        if self.gender == 'Male':
            details += "He"
        else:
            details += "She"
        return details + f" is {self.name} with DOB = {self.date_of_birth}"

    def get_dob(self):
        return self.date_of_birth

    def get_marks(self):
        try:
            value = getattr(self, "marks_of_student")
            return value
        except Exception as exc:
            return "Marks are not defined!"


obj1 = StudentRegistrationForm("Lincon", "Fotso", "01/01/2001",
                               "Male")

obj2 = StudentRegistrationForm("Ram", "Singh", "02/02/2002",
                               "Male")

print(obj1.get_details())

print(obj2.get_details())

obj3 = StudentRegistrationForm("Vithya", "Sharma", "03/03/2003",
                               "Female")
print(obj3.get_details())

obj1.set_marks(98)

print(obj1.get_marks())

print(obj2.get_marks())
