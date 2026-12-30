class Machine:
    def __init__(self, name):
        self._name = name

    def __str__(self):
        return f"Machine(name={self._name})"


    def get_name(self):
        return self._name


    def set_name(self, value):
        self._name = value
        
def main():
    machine = Machine("Robot")
    print(machine.get_name())
    machine.set_name("Asha")
    print(machine.get_name())

main()