class AlarmMixin:
    def on(self):
        print("Alarm is on")
    def off(self):
        print("Alarm is off")

class Vehicle:
    def __init__(self, people):
        self.people = people

    def activate(self):
        return f"Vehicle with {self.people} people is activated"
class Car(Vehicle,AlarmMixin):
    def __init__(self, people):
        super().__init__(people)

    def start(self):
        return f"Car with {self.people} people is started"

def main():
    car = Car(4)
    print(car.start())
    car.on()

main()