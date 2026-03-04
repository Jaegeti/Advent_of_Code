def read_file():
    with open("2025/day1/input.txt") as file:
        data_l = file.readlines()
    data = []
    for x in data_l:
        direction = x[0]
        value = int(x[1:])
        data.append((direction,value))
    return data

def spin_dial(dial, direction, counter):
    if direction == "R":
        if dial == 99:
            dial = 0
        else:
            dial += 1
    elif direction == "L":
        if dial == 0:
            dial = 99
        else:
            dial -= 1
    if dial == 0:
        counter += 1
    return dial, counter

if __name__ == "__main__":
    dial = 50
    counter = 0
    data = read_file()
    for x in data:
        print(f"{dial} -> {x[0]}{x[1]}")
        for i in range(x[1]):
            dial, counter = spin_dial(dial, x[0], counter)
    print(f"End: {dial}")
    print(f"Counter: {counter}")