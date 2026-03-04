def read_file():
    with open("2025/day2/input.txt") as file:
        data_l = file.read().split(",")
    data = []
    for values in data_l:
        values2 = values.split("-")
        value1 = int(values2[0])
        value2 = int(values2[1])
        data.append((value1, value2))
    return data

def get_sum(x):
    summe = 0
    for i in range(x[0], x[1]+1):
        i = str(i)
        length = len(i)
        if length % 2 == 0:
            half_len = int(length/2)
            if i[:half_len] == i[half_len:]:
                summe += int(i)
    return summe

if __name__ == "__main__":
    data = read_file()
    summe = 0
    for x in data:
        summe += get_sum(x)
    print(f"Sum: {summe}")