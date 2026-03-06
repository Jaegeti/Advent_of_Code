def read_file():
    with open("2024/day4/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        data.append(row.replace("\n",""))
    return data

if __name__ == "__main__":
    data = read_file()
    print(data)
    result = 0
    print(f"Result: {result}")