# Very basic OOP example in Python

class Dog:
    # Constructor: runs when you create a new Dog object
    def __init__(self, name, age):
        self.name = name  # attribute
        self.age = age    # attribute

    # Method: behavior of the Dog
    def bark(self):
        print(f"{self.name} says: Woof!")

    def get_info(self):
        print(f"My name is {self.name} and I am {self.age} years old.")


# Creating objects (instances) of the Dog class
dog1 = Dog("Tommy", 3)
dog2 = Dog("Bruno", 5)

# Using methods
dog1.get_info()
dog1.bark()

dog2.get_info()
dog2.bark()