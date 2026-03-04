def read_file():
    with open("2025/day6/xandi") as file:
        data_l = file.readlines()
    data = []
    data_end = len(data_l)-1
    col = []
    for i in range(len(data_l[0])):
        zahl = ""
        for j in range(data_end):
            zahl = zahl + data_l[j][i]
        if zahl.split() == []:
            data.append(col)
            col = []
        else:
            col.append(int(zahl.split()[0]))
    calc = []
    for char in data_l[data_end]:
        if char == "+" or char == "*":
            calc.append(char)
    data.append(calc)
    return data

def get_sum(data):
    summe = 0
    data_end = len(data)-1
    for i, row in enumerate(data[:-1]):
        if data[data_end][i] == "+":
            summe += sum(row)
        elif data[data_end][i] == "*":
            summe2 = 1
            for number in row:
                summe2 *= number
            summe += summe2
    return summe

if __name__ == "__main__":
    data = read_file()
    summe = get_sum(data)
    print(f"Sum: {summe}")