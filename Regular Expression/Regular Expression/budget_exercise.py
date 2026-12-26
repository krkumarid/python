from collections import defaultdict
import re

data = """
Day             Electricity            Coffee      Cleaning
Monday          100                    50          400
Tuesday         120                    60          250
Wednesday       130                    70          300
"""
categories =  defaultdict(float)
days = defaultdict(float)
lines = re.split(r'\n', data)
header = None
for line in lines:
    if re.search(r"^\s*$", line):
        continue
    fields = re.split("\s+", line)

    if header is None:
        header = fields
        continue

    day =fields.pop(0)
    for i, field in enumerate(fields):
        heading = header[i + 1]
        days[day] += float(field)
        categories[heading] += float(field)

print( header)
print(days)
print(categories)


