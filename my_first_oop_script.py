# Define your first class
class StudentProfile:
    # The constructor method to initialize attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # A method (behavior) that prints a greeting
    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

# --- Object Instantiation ---
# Creating actual objects (instances) from the class blueprint
student_1 = StudentProfile("Garrison", 25)
student_2 = StudentProfile("Alex", 30)

# Accessing attributes and calling methods
student_1.introduce()
student_2.introduce()

print(f"Direct attribute check: {student_1.name} is {student_1.age} years old.")