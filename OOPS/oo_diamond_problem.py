class Device:
    def __init__(self, model):
        self.model = model

    def activate(self):
        return f"Device {self.model} is activated"

class Camera(Device):
    def __init__(self, model):
        self.model = model

    def __str__(self):
        return f"Camera: {self.model}"

    def take_photo(self):
        return f"Camera {self.model} is taking a photo"

    #    return f"Camera {self.model} is activated"
            #return f"Camera {self.model} is activated"

class Phone(Device):
    
    def make_call(self):
        return f"Phone {self.model} ({self.brand}) is making a call"

   # def activate(self):
       # return f"Phone {self.model} ({self.brand}) is activated"

class Smartphone(Camera, Phone):
    def __init__(self, model, brand):
        Camera.__init__(self, model)
        self.brand = brand

    def __str__(self):
        return f"Smartphone: {self.model} ({self.brand})"


def main():
    device = Smartphone("Galaxy S21", "Samsung")
    print(device)
    print(device.take_photo())
    print(device.make_call())

    print(Smartphone.mro()) 
    print(device.activate())

main()