def read_file():
    with open("2025/day7/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        data.append(row.strip())
    return data

def get_timelines(data):
    timelines = 0
    width = len(data[0])
    poses = {int((width-1)/2):1}
    for row in data[2::2]:
        poses2 = {}
        for pos in poses:
            if row[pos] == "^":
                if pos-1 in poses2:
                    poses2[pos-1] += poses[pos]
                else:
                    poses2[pos-1] = poses[pos]
                if pos+1 in poses2:
                    poses2[pos+1] += poses[pos]
                else:
                    poses2[pos+1] = poses[pos]
            else:
                if pos in poses2:
                    poses2[pos] += poses[pos]
                else:
                    poses2[pos] = poses[pos]
        poses = poses2
    for pos in poses:
        timelines += poses[pos]
    return timelines

if __name__ == "__main__":
    data = read_file()
    timelines = get_timelines(data)
    print(f"Timelines: {timelines}")