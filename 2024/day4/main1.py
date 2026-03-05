def read_file():
    with open("2024/day4/test.txt") as file:
        data_l = file.readlines()
    data = []
    return data

if __name__ == "__main__":
    data = read_file()
    xmas = 0
    print(f"XMAS: {xmas}")