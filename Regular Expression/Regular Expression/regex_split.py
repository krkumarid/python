import re

def main():
    text = "Hello, World! This is a test."
    pattern = r'\s*,\s*'
    result = re.split(pattern, text)
    print(result)

    test = "One, Two, Three,four"
    result = re.split(r'\s*,\s*', test)
    print(result)

if __name__ == "__main__":
    main()