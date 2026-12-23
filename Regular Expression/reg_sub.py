import re

def main():
    text="Hello Rajeev.How are you?, Rajeev."
    #text =re.sub("Rajeev","Asha",text)
    text = re.sub(r"R\w+","Asha",text)
    print(text)

main()
