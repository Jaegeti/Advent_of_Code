def read_file():
    with open("2026/day2/input.txt") as file:
        data = file.read()
    counts = {'r':0, 'o':0, 'y':0, 'g':0, 'b':0, 'v':0}
    for c in data[:-1]:
        counts[c] += 1
    return counts

def get_max_distance(counts):
    distance = 0
    map = {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6}
    start = 'r'
    for end in ['r', 'v', 'b', 'g', 'y','o']:
        while counts[end] > 0:
            if map[start] < map[end]:
                distance += map[end] - map[start]
            elif map[start] > map[end]:
                distance += 6 - map[start] + map[end]
            else:
                distance += 6
            start = end
            counts[end] -= 1
    return distance

if __name__ == "__main__":
    counts = read_file()
    max_distance = get_max_distance(counts)
    print(max_distance)