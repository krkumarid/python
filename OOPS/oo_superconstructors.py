
class Machine:
    def __init__(self,id,name):
        print("Machine created")
        self.id = id
        self.name = name

class Car(Machine):
    def __init__(self,id,name,type):
        #Machine.__init__(self,id,name)
        super().__init__(id,name)
        self.type = type
    def __str__(self):
        return f"Car(id={self.id}, name={self.name}, type={self.type})"


def main():
    #car = Car()
    car = Car(1,"Volvo", "XC90")
    print(car)

main()