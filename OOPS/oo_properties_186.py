class Person:
    def __init__(self, age):
       # self.name = name
        self.age = age



    def get_age(self):
        return self._age


    def set_age(self, value):
        
        if value < 0 or value >125:
            raise ValueError("Age must be between 0 and 125")
        self._age = value
    age = property(fget=get_age, fset=set_age)


def main():
    person = Person(47)

    person.age = 48
    print(person.get_age())



main()