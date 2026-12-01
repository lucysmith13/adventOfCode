import csv

list = []
with open("day1.csv") as csvfile:
    rdr = csv.reader(csvfile)
    for row in rdr:
        list.append(row)

list = sorted(list, reverse=True)
print(list)
top3 = []
while len(top3) != 3:
    for i in range(0, len(list) + 1):
        if list[i] == list[i - 1]:
            top3.append(list[i])

print(top3)

