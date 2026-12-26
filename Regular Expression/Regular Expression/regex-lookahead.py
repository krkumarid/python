import re

def main():
    text = "You could get a developer job. E.g. in robotics. Maybe. or Web development"

    results = re.findall(r"\s+(\w+)\.(?=\s+|$)", text)
    print(results)

main()