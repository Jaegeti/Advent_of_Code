def read_file():
    with open("2025/day3/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        row = int(row)
        data.append([char for char in str(row)])
    return data

def get_sum(row):
    batteries = 12
    summen = [0 for x in range(batteries)]
    summe = ""
    for i, char in enumerate(row):
        row_len = len(row)
        char = int(char)
        for j in range(batteries):
            if char > summen[j] and i < row_len-batteries+j+1:
                summen[j] = char
                #print(j+1, summen[j])
                for k in range(j+1,batteries):
                    summen[k] = 0
                break
    for i in range(batteries):
        summe += str(summen[i])
    return int(summe)

if __name__ == "__main__":
    data = read_file()
    summe = 0
    for row in data:
        summe += get_sum(row)
    print(f"Sum: {summe}")