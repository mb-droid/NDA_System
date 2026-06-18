# Key understanding:
# - Class = blueprint
# - person1, person2 = individual objects (instances)
# - Each has their own name and age
# - All share the same methods (greet, have_birthday)

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def greet(self):
        print(f"Hello, my name is {self.name} ")
    
    def have_birthday(self):
        self.age += 1
        print(f"Happy Birthday, {self.name}! You are {self.age} years old today ")


bob = Person("Bob", 2)
print(bob.name, bob.age)
bob.have_birthday()
