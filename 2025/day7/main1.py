def read_file():
    with open("2025/day7/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        data.append(row.strip())
    return data

def get_splits(data):
    splits = 0
    width = len(data[0])
    poses = {int((width-1)/2)}
    for row in data[1:]:
        poses2 = []
        for pos in poses:
            if row[pos] == "^":
                poses2.extend([pos-1, pos+1])
                splits += 1
            else:
                poses2.append(pos)
        poses = set()
        for pos in poses2:
            poses.add(pos)
    return splits

if __name__ == "__main__":
    data = read_file()
    splits = get_splits(data)
    print(f"Splits: {splits}")