class Animak:
    def speak(self):
        print("I am an animal")

class Cat(Animak):
    #def speak(self):
    #    print("Meow")
    pass




def main():
    cat = Cat()
    cat.speak()

main()
