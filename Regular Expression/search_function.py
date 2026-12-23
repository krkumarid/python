import re

def main():
    text="""
         one
         two
         three
    """
    result = re.search(r"two",text)
    if result is None:
        print("Match found!")
    else:
        print(f"{result.group(0)}")
main()