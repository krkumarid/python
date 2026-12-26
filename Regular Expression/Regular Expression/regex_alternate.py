import re

def main():
    text = "Hello Rajeev,Hello Sreehsa, How are you doing?"
    # result = re.sub(r'Rajeev|Sreehsa', 'Asha', text)
    result = re.sub(r"Hello (Rajeev|Sreehsa)", r"Hi \1" , text)
    print(result)

if __name__ == "__main__":
    main()