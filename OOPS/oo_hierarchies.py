class Animal:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Animal: {self.name}"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def __str__(self):
        return f"Dog: {self.name} ({self.breed})"

class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def __str__(self):
        return f"Cat: {self.name} ({self.color})"
class Tiger(Cat):
    def __init__(self, name, color, stripes):
        super().__init__(name, color)
        self.stripes = stripes

    def __str__(self):
        return f"Tiger: {self.name} ({self.color}, {self.stripes} stripes)"

class SiberianTiger(Tiger):
    def __init__(self, name, color, stripes, region):
        super().__init__(name, color, stripes)
        self.region = region

    def __str__(self):
        return f"Siberian Tiger: {self.name} ({self.color}, {self.stripes} stripes, {self.region})"

def main():
    dog1 = Dog("Buddy", "Golden Retriever")
    print(dog1)
    cat1 = Cat("Whiskers", "Black")
    print(cat1)
    tiger1 = Tiger("Stripes", "Orange", 12)
    print(tiger1)

main()