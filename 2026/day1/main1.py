def read_file():
    with open("2026/day1/input.txt") as file:
        data_l = file.read().split("\n")
        data = []
        for number in data_l[:-1]:
            data.append(int(number))
    return sorted(data)

def find_common(data):
    most_common = [0, 0]
    last_number = 0
    i = 1
    for number in data:
        if last_number == number:
            i += 1
        else:
            if i > most_common[1]:
                most_common[0] = last_number
                most_common[1] = i
            i = 1
        last_number = number
    return most_common[0]

if __name__ == "__main__":
    data = read_file()
    most_commons = []
    for _ in range(3):
        most_common = find_common(data)
        while most_common in data:
            data.remove(most_common)
        most_commons.append(most_common)
    erg = most_commons[0]*most_commons[1]*most_commons[2]
    print(erg)