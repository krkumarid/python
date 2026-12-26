import re

def main():
   
    text = "Oranges are nice"
    print(re.sub(r"O\w+s", "Bananas", text))

    regex = re.compile(r"O\w+s")
    print(re.sub( regex, "Bananas", text))

main()
