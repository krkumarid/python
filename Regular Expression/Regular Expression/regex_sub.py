import re

def main():
    text = "Hello Rajeev, How are you, Rajeev?"
    text = re.sub(r'Rajeev', 'Asha', text)
    print(text)
    text = re.sub(r"R\w+", "Asha", text)
    print(text)

main()