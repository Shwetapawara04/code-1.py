class Student:

    def __init__(self):
        self.name = "Rahul"
        self.rollno = 101
        self.course = "MCA"

    def display(self):
        print("Student Details")
        print("----------------")
        print("Name:", self.name)
        print("Roll Number:", self.rollno)
        print("Course:", self.course)


s1 = Student()

s1.display()
