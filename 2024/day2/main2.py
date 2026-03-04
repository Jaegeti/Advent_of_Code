def read_file():
    with open("2024/day2/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        data.append([int(level) for level in row.split()])
    return data

if __name__ == "__main__":
    data = read_file()
    safe = 0
    for report in data:
        safe_b = True
        dif1 = report[1]-report[0]
        asc = True
        if dif1 < 0:
            asc = False
        for i in range(len(report)-1):
            if safe_b == True:
                dif = report[i+1]-report[i]
                asc2 = True
                if dif < 0:
                    asc2 = False
                if dif == 0 or abs(dif) > 3 or asc != asc2:
                    safe_b = False
        if safe_b == False:
            for i in range(len(report)):
                report2 = report.copy()
                report2.pop(i)
                safe_b = True
                dif1 = report2[1]-report2[0]
                asc = True
                if dif1 < 0:
                    asc = False
                for i in range(len(report2)-1):
                    dif = report2[i+1]-report2[i]
                    asc2 = True
                    if dif < 0:
                        asc2 = False
                    if dif == 0 or abs(dif) > 3 or asc != asc2:
                        safe_b = False
                if safe_b == True:
                    break
        if safe_b == True:
            safe += 1
    print(f"Safe Reports: {safe}")