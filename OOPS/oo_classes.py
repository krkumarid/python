
class Person:
    def eat(self):
        print("i am Eating")

    def talk(self):
        print("Hello")

def main():
    person1 = Person()
    person2 = Person()

    person1.talk()
    person2.eat()   
    
    
main()