def read_file():
    with open("2026/day2/input.txt") as file:
        data = file.read()
    return data

def get_distance(start, end):
    map = {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6}
    if map[start] < map[end]:
        distance = map[end] - map[start]
    elif map[start] > map[end]:
        distance = 6 - map[start] + map[end]
    else:
        distance = 6
    return distance

if __name__ == "__main__":
    path = read_file()
    last_step = 'r'
    distance = 0
    for step in path[:-1]:
        distance += get_distance(last_step, step)
        last_step = step
    print(distance)