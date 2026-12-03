import math

counts = {}

with open("chal1.txt", "r", encoding="utf-8") as file:
    for line in file:
        id_number = int(line)
        counts[id_number] = counts.get(id_number, 0) + 1

count1 = math.inf
count2 = math.inf
count3 = math.inf
num1 = 0
num2 = 0
num3 = 0

for num, count in counts.items():
    if count < count1:
        count3, num3 = count2, num2
        count2, num2 = count1, num1
        count1, num1 = count, num
    elif count < count2:
        count3, num3 = count2, num2
        count2, num2 = count, num
    elif count < count3:
        count3, num3 = count, num

print(num1 * num2 * num3)

