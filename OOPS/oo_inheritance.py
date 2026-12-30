import re
class IDException(Exception):
    pass
class Machine:
    def __init__(self, name,id):
        self._name = name
        self._id = id
        if re.search(r'\d', self._id) is None:
            raise IDException("ID must be a  number")

    def __str__(self):
        return f"Machine(name={self._name}, id={self._id})"


    def get_name(self):
        return self._name


    def set_name(self, value):
        self._name = value

    def set_id(self, value):
        self._id = value
class Car(Machine):
    pass
def main():
    car = Car("Toyota", "abcd")
    print(car.get_name())
    car.set_name("Honda")
    print(car.get_name())
    print(car)

main()