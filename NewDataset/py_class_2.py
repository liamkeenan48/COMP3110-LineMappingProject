class Person:
    def __init__(self, name, age=0):
        self.name = name
        self.age = age

    def say_hello(self):
        print("Hi, I am", self.name)

    def describe(self):
        print("Age:", self.age)
