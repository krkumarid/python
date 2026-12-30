
class Widget:
    count = 0
    def __init__(self, name):
        print("Widget created")
        self._name = name
        Widget.count += 1
        print(f"Total widgets created: {Widget.count}")
        
    def __str__(self):
        return f"Widget(name={self._name})"


def main():
    widget1 = Widget("Button")
    print(widget1)
   # print(f"Total widgets created: {Widget.count}")
    widget2 = Widget("Label")
    print(widget2)
   # print(f"Total widgets created: {Widget.count}")
main()