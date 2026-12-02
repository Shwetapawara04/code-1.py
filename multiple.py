,
# First Parent Class
class Father:

    def gardening(self):
        print("Father's Skill: Gardening")


# Second Parent Class
class Mother:

    def cooking(self):
        print("Mother's Skill: Cooking")


# Child Class
class Child(Father, Mother):
    pass


# Creating Object
obj = Child()

obj.gardening()
obj.cooking()
