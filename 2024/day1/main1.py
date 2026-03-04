def read_file():
    with open("2024/day1/input.txt") as file:
        data_l = file.readlines()
    data = []
    for x in data_l:
        direction = x[0]
        value = int(x[1:]) % 100
        data.append((direction,value))
    return data

if __name__ == "__main__":
    dial = 50
    counter = 0
    data = read_file()

    print(f"End: {dial}")
    print(f"Counter: {counter}")