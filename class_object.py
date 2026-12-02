class Student:

    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno

    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.rollno)


s1 = Student("Rahul", 101)

s1.display()
