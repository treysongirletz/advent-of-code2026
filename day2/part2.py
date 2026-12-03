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
r_count = 0
o_count = 0
y_count = 0
g_count = 0
b_count = 0
v_count = 0

for char in program:
    match char:
        case "r":
            r_count += 1
        case "o":
            o_count += 1
        case "y":
            y_count += 1
        case "g":
            g_count += 1
        case "b":
            b_count += 1
        case "v":
            v_count += 1

new_program = ('r' * r_count) + ('v' * v_count) + ('b' * b_count) + ('g' * g_count) + ('y' * y_count) + ('o' * o_count)
current_char = "r"

for char in new_program:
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