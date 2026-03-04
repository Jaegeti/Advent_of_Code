def read_file():
    with open("2024/day1/input.txt") as file:
        data_l = file.readlines()
    list1 = []
    list2 = []
    for row in data_l:
        list1.append(int(row.split()[0]))
        list2.append(int(row.split()[1]))
    return list1,list2

if __name__ == "__main__":
    list1,list2 = read_file()
    similarity = 0
    for point1 in list1:
        similarity += point1 * list2.count(point1)
    print(f"Similarity Score: {similarity}")