from math import sqrt

def read_file():
    with open("2025/day9/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        row2 = row.strip().split(",")
        row3 = []
        for value in row2:
            row3.append(int(value))
        data.append(row3)
    return data

def get_larg_rec(data):
    areas = []
    for i, tile in enumerate(data):
        for tile2 in data[i+1:]:
            x = tile[0]-tile2[0]
            if x < 0:
                x *= -1
            x += 1
            y = tile[1]-tile2[1]
            if y < 0:
                y *= -1
            y += 1
            areas.append(x*y)
    larg_area = max(areas)
    return larg_area

if __name__ == "__main__":
    data = read_file()
    larg_area = get_larg_rec(data)
    print(f"Largest Rectangle Area: {larg_area}")