def read_file():
    with open("2025/day5/input.txt") as file:
        data_l = file.readlines()
    data = []
    values = []
    toggle = False
    for row in data_l:
        if row == "\n":
            toggle = True
        elif toggle == False:
            row = row.split()[0].split("-")
            for i in range(len(row)):
                row[i] = int(row[i])
            data.append(row)
        elif toggle == True:
            values.append(int(row.split()[0]))
    return data, values

def is_fresh(data, value):
    for period in data:
        if value >= period[0] and value <= period[1]:
            return 1
    return 0

if __name__ == "__main__":
    data, values = read_file()
    fresh = 0
    for value in values:
        fresh += is_fresh(data, value)
    print(f"Fresh: {fresh}")