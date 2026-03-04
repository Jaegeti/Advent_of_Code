def read_file():
    with open("2024/day1/input.txt") as file:
        data_l = file.readlines()
    list1 = []
    list2 = []
    for row in data_l:
        list1.append(int(row.split()[0]))
        list2.append(int(row.split()[1]))
    return sorted(list1),sorted(list2)

if __name__ == "__main__":
    list1,list2 = read_file()
    distance = 0
    for pos1,pos2 in zip(list1,list2):
        distance += abs(pos1-pos2)
    print(f"Distance: {distance}")