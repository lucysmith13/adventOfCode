import csv
from collections import Counter

counts = Counter()

list = []
with open("c:/Users/lucya/OneDrive - Cardiff University/[00] Year 1/CM5106/Advent of Code/day1.csv", encoding="utf-8-sig") as csvfile:
    rdr = csv.reader(csvfile)
    for row in rdr:
        counts[row[0]] += 1

top3 = counts.most_common()[:-3-1:-1] 

numbers = []
for value, count in top3:
    numbers.append(value)

result = 1
for num in numbers:
    result *=int(num)

print(result)


