class Machine:

    _count = 0
    def __init__(self):
        print("Machine created")
        Machine._count += 1
        self._id = Machine._count
        
        
        print(f"Total machines created: {Machine._count}")
    
    def __str__(self):
        return f"Machine ID: {self._id}"
    
    def get_id(self):
        return self._id
    @classmethod
    def create_machine(cls):
        return("Unknown")
    
    @classmethod
    def get_id(cls):
        print("Class method called")
        return cls._count
        
def main():
    machine1 = Machine()
    print(machine1.get_id())
    machine2 = Machine()
    print(machine2.get_id())
    machine3 = Machine()
    print(machine3.get_id())
    machine4 = Machine.create_machine()
    print(machine4)
    print(f"Total machines created: {Machine.get_id()}")

    for x in dir(Machine):
        print(x)

    print(Machine.mro())

main()