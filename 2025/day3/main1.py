def read_file():
    with open("2025/day3/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        row = int(row)
        data.append([char for char in str(row)])
    return data

def get_sum(row):
    summe = [0,0,0]     # x, y, sum
    for i, char in enumerate(row):
        row_len = len(row)
        char = int(char)
        if char > summe[0] and i != row_len-1:
            summe[0] = char
            summe[1] = 0
        elif char > summe[1]:
            summe[1] = char
    summe[2] = str(summe[0]) + str(summe[1])
    return int(summe[2])

if __name__ == "__main__":
    data = read_file()
    summe = 0
    for row in data:
        summe += get_sum(row)
    print(f"Sum: {summe}")