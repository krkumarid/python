class Cat:
    def __init__(self,name,weight):
        self._name = name
        self._weight = weight
    def __str__(self):
        return f"Name: {self._name}\nWeight: {self._weight:.1f} Kg"

    def introduce(self):
        print(f"Hello, My name is {self._name}. I weigh {self._weight:.1f} Kg")

def main():
    cat1 = Cat("Ruffles", 4.5)
    cat2 = Cat("Tiddles", 5.2)

    cat1.introduce()
    cat2.introduce()

    cat_string = str(cat1)
    print(cat_string)

    print(str(cat2))
main()
