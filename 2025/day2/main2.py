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
    prim_numb = [2,3,5,7]
    for i in range(x[0], x[1]+1):
        i = str(i)
        length = len(i)
        invalids = []
        final_invalid = False
        #print(f"{i}:")
        for prim in prim_numb:
            if length % prim == 0:
                part_len = int(length/prim)
                parts = []
                invalid = True
                for j in range(prim):
                    parts.append(i[j*part_len:(j+1)*part_len])
                #for part in parts:
                    #print(f"{prim}: {part}")
                for j in range(len(parts)-1):
                    if parts[j] != parts[j+1]:
                        invalid = False
                invalids.append(invalid)
        for part_invalid in invalids:
            if part_invalid == True:
                final_invalid = True
        if final_invalid == True:
            summe += int(i)
        #print(f"Invalid? {final_invalid}\n")
    return summe

if __name__ == "__main__":
    data = read_file()
    summe = 0
    for x in data:
        summe += get_sum(x)
    print(f"Sum: {summe}")