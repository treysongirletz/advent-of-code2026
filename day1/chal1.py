with open("chal1.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

ids = [int(line) for line in lines]
ids.sort()
count1 = 0
count2 = 0
count3 = 0
num1 = 0
num2 = 0
num3 = 0
count = 0

for i, num in enumerate(ids):
    count += 1

    if i + 1 < len(ids) and num == ids[i + 1]:
        continue

    if count >= count1:
        count3, num3 = count2, num2
        count2, num2 = count1, num1
        count1, num1 = count, num

    elif count >= count2:
        count3, num3 = count2, num2
        count2, num2 = count, num
        
    elif count >= count3:
        count3, num3 = count, num

    count = 0

multiplied = num1 * num2 * num3

print(multiplied)