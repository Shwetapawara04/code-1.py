# Parent Class
class Parent:

    def show_parent(self):
        print("This is Parent Class")


# Child Class
class Child(Parent):

    def show_child(self):
        print("This is Child Class")


# Creating Object
obj = Child()

obj.show_child()
obj.show_parent()
