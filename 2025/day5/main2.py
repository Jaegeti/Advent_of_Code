def read_file():
    with open("2025/day5/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        if row == "\n":
            return data
        else:
            row = row.split()[0].split("-")
            for i in range(len(row)):
                row[i] = int(row[i])
            data.append(row)
    return data

def combine_ranges(data):
    ranges = []
    for period1 in data:
        for period2 in data:
            if period1 == period2:
                pass
            elif (period1[0] >= period2[0] and period1[0] <= period2[1]) or (period1[1] >= period2[0] and period1[1] <= period2[1]):
                ranges.extend([[min(period1 + period2), max(period1 + period2)]])
                for period3 in data:
                    if period3 != period1 and period3 != period2 and period3 not in ranges:
                        ranges.append(period3)
                return ranges, True
    return data, False
        
def is_fresh(data):
    fresh = 0
    for period in data:
        fresh += period[1] - period[0]+1
    return fresh

if __name__ == "__main__":
    data = read_file()
    tinue = True
    while tinue == True:
        data, tinue = combine_ranges(data)
    fresh = is_fresh(data)
    print(f"Fresh: {fresh}")