
class Animal:
    def eat(self):
        print("I am eating")

    def speak(self):
        print("I am an animal")

class Cat(Animal):
    def speak(self):
        print("I am a cat,Meow")


def main():
    cat = Cat()
    cat.speak()
    cat.eat()
    

main()