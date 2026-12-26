import re

def main():
    text = "Hello Bob"
    print( re.match(r".*bob",text)) #None
    print( re.match(r".*bob",text, re.IGNORECASE)) #<re.Match object; span=(0, 4), match='Hello'>

    print( re.sub(r"bob", "Asha", text, flags=re.IGNORECASE))

main()