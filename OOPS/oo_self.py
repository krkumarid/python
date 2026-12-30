


class Person:
    def __init__(self,name):
        self._name = name
        print(f"{self._name} created")
        print(id(self))
    def eat(self):
        print(f"I am Eating")

    def talk(self):
        print("Hello")

def main():
    person1 = Person("RAjeev")
    person2 = Person("Asha")
    person1.age =47
    person2.age = 48
    print(person1.age)
    print(person2.age)
    print( person1._name)
    person1.talk()
    print( person2._name)
    person2.eat()   
    
    
main()