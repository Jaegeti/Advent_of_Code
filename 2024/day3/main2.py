def read_file():
    with open("2024/day3/input.txt") as file:
        data_l = file.readlines()
    data2 = []
    for row in data_l:
        row2 = [section for section in row.split('m')]
        for section in row2:
            row3 = [section2 for section2 in section.split('d')]
            for section2 in row3:
                data2.append([section3 for section3 in section2.split(')')])
    data = []
    for section in data2:
        for section2 in section:
            data.append(section2)
    return data

if __name__ == "__main__":
    data = read_file()
    result = 0
    digits = ['0','1','2','3','4','5','6','7','8','9']
    enabled = True
    for section in data:
        if section == "on't(":
            enabled = False
        elif section == "o(":
            enabled = True
        elif section[:3] == "ul(" and section[-1] in digits and enabled == True:
            corr = False
            mults = section[3:].split(',')
            for mult in mults:
                for char in mult:
                    if char not in digits:
                        corr = True
            if corr == False:
                result += int(mults[0])*int(mults[1])
    print(f"Result: {result}")