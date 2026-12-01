def read_file():
    with open("2026/day1/input.txt") as file:
        data_l = file.read().split("\n")
        data = []
        for number in data_l[:-1]:
            data.append(int(number))
    return sorted(data)

def find_rare(data):
    most_rare = [0, 1000]
    last_number = data[0]
    i = 0
    for number in data:
        if last_number == number:
            i += 1
        else:
            if i < most_rare[1]:
                most_rare[0] = last_number
                most_rare[1] = i
            i = 1
        last_number = number
    return most_rare[0]

if __name__ == "__main__":
    data = read_file()
    most_rares = []
    for _ in range(3):
        most_rare = find_rare(data)
        while most_rare in data:
            data.remove(most_rare)
        most_rares.append(most_rare)
    erg = most_rares[0]*most_rares[1]*most_rares[2]
    print(erg)