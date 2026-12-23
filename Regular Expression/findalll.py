import re

def main():
    text="""
        1. Apple
        2. Orange
        3. Banana
        4. Cherries
        5. Strawberries
    """

    result = re.findall(r"(\d\.\s+\w+)",text) #List ['1. Apple', '2. Orange', '3. Banana', '4. Cherries', '5. Strawberries']

    print(result)
    result=re.findall(r"(\d+)\.\s+(\w+)",text)
    print(result) #tuple [('1', 'Apple'), ('2', 'Orange'), ('3', 'Banana'), ('4', 'Cherries'), ('5', 'Strawberries')]

main()