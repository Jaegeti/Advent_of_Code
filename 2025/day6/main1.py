def read_file():
    with open("2025/day6/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        data.append(row.split())
    return data

def get_sum(data):
    summe = 0
    data_end = len(data)-1
    for i in range(len(data[data_end])):
        if data[data_end][i] == "+":
            summe2 = 0
            for j in range(data_end):
                summe2 += int(data[j][i])
        elif data[data_end][i] == "*":
            summe2 = 1
            for j in range(data_end):
                summe2 *= int(data[j][i])
        summe += summe2
    return summe

if __name__ == "__main__":
    data = read_file()
    summe = get_sum(data)
    print(f"Sum: {summe}")