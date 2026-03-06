def read_file():
    with open("2024/day4/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        data.append(row.replace("\n",""))
    return data

if __name__ == "__main__":
    data = read_file()
    m = len(data)
    n = len(data[0])
    xmas = 0
    for i in range(m):
        for j in range(n):
            place = [True for _ in range(4)]   # Top, Bottom, Left, Right
            if i-3 < 0:
                place[0] = False
            if i+3 >= m:
                place[1] = False
            if j-3 < 0:
                place[2] = False
            if j+3 >= n:
                place[3] = False
            if place[0] and data[i][j]+data[i-1][j]+data[i-2][j]+data[i-3][j] == "XMAS":
                xmas += 1
            if place[0] and place[3] and data[i][j]+data[i-1][j+1]+data[i-2][j+2]+data[i-3][j+3] == "XMAS":
                xmas += 1
            if place[3] and data[i][j]+data[i][j+1]+data[i][j+2]+data[i][j+3] == "XMAS":
                xmas += 1
            if place[1] and place[3] and data[i][j]+data[i+1][j+1]+data[i+2][j+2]+data[i+3][j+3] == "XMAS":
                xmas += 1
            if place[1] and data[i][j]+data[i+1][j]+data[i+2][j]+data[i+3][j] == "XMAS":
                xmas += 1
            if place[1] and place[2] and data[i][j]+data[i+1][j-1]+data[i+2][j-2]+data[i+3][j-3] == "XMAS":
                xmas += 1
            if place[2] and data[i][j]+data[i][j-1]+data[i][j-2]+data[i][j-3] == "XMAS":
                xmas += 1
            if place[0] and place[2] and data[i][j]+data[i-1][j-1]+data[i-2][j-2]+data[i-3][j-3] == "XMAS":
                xmas += 1
    print(f"XMAS: {xmas}")