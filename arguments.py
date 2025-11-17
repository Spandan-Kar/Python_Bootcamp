# Functions with more than one input
def greet_with(name, location):
    print(f"Hello {name}")
    print(f"What is it like in {location}")

name= input("What is your name?")
location= input("WHere do you live?")

greet_with(name, location)