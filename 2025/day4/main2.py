def read_file():
    with open("2025/day4/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        data.append([char for char in row.split()[0]])
    return data

def is_accessable(data, y, x, pos):
    counter = 0
    removed = 0
    changed = False
    y1 = y
    x1 = x
    if pos[2] == True:
        y1 -= 1
    if pos[3] == True:
        x1 -= 1
    for i in range(pos[0]):
        for j in range(pos[1]):
            if data[y1+i][x1+j] == "@":
                counter += 1
    if counter < 5:
        data[y][x] = "."
        removed = 1
        changed = True
    return [data, removed, changed]

if __name__ == "__main__":
    data = read_file()
    removed = 0
    repeat = True
    row_len = len(data[0])
    column_len = len(data)
    while repeat == True:
        changed = []
        for y, row in enumerate(data):
            for x, char in enumerate(row):
                if data[y][x] == "@":
                    pos = [3,3,True,True,"DEFAULT"]
                    if y == 0 and x == 0:
                        pos = [2,2,False,False,"TOP_LEFT"]
                    elif y == 0 and x == row_len-1:
                        pos = [2,2,False,True,"TOP_RIGHT"]
                    elif y == column_len-1 and x == 0:
                        pos = [2,2,True,False,"BOTTOM_LEFT"]
                    elif y == column_len-1 and x == row_len-1:
                        pos = [2,2,True,True,"BOTTOM_LEFT"]
                    elif y == 0:
                        pos = [2,3,False,True,"TOP"]
                    elif y == column_len-1:
                        pos = [2,3,True,True,"BOTTOM"]
                    elif x == 0:
                        pos = [3,2,True,False,"LEFT"]
                    elif x == row_len-1:
                        pos = [3,2,True,True,"RIGHT"]
                    return_data = is_accessable(data, y, x, pos)
                    data = return_data[0]
                    removed += return_data[1]
                    changed.append(return_data[2])
        if not True in changed:
            repeat = False
    print(f"Removed: {removed}")