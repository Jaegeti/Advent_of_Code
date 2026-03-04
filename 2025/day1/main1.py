def read_file():
    with open("2025/day1/input.txt") as file:
        data_l = file.readlines()
    data = []
    for x in data_l:
        direction = x[0]
        value = int(x[1:]) % 100
        data.append((direction,value))
    return data

def spin_dial(dial, direction, value):
    if direction == "R":
        if dial+value > 99:
            dial = dial-100+value
        else:
            dial = dial+value
    elif direction == "L":
        if dial-value < 0:
            dial = dial+100-value
        else:
            dial = dial-value
    return dial

if __name__ == "__main__":
    dial = 50
    counter = 0
    data = read_file()
    for x in data:
        print(f"{dial} -> {x[0]}{x[1]}")
        dial = spin_dial(dial, x[0], x[1])
        if dial == 0:
            counter += 1
    print(f"End: {dial}")
    print(f"Counter: {counter}")

# 34min 30sec