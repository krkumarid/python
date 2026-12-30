


class Person:
    def __init__(self,name):
        print(f"{name} created")

    def eat(self):
        print(f"I am Eating")

    def talk(self):
        print("Hello")

def main():
    person1 = Person("RAjeev")
    person2 = Person("Asha")

    person1.talk()
    person2.eat()   
    
    
main()