colours = {
    "r": 0,
    "o": 1,
    "y": 2, 
    "g": 3,
    "b": 4,
    "v": 5
}

with open("chal1.txt", "r", encoding="utf-8") as file:
    program = file.read().strip()

total_dist = 0
current_char = "r"

for char in program:
    cur_value = colours.get(current_char)
    next_value = colours.get(char)

    if current_char == char:
        total_dist += 6
    elif cur_value < next_value:
        total_dist += next_value - cur_value
    else:
        total_dist += 6 - (cur_value - next_value)

    current_char = char
        
print(total_dist)