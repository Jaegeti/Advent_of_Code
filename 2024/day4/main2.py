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
            place = True
            if i-1 < 0 or i+1 >= m or j-1 < 0 or j+1 >= n:
                place = False
            if place and data[i-1][j-1]+data[i][j]+data[i+1][j+1] == "MAS" and data[i+1][j-1]+data[i][j]+data[i-1][j+1] == "MAS":
                xmas += 1
            elif place and data[i-1][j-1]+data[i][j]+data[i+1][j+1] == "SAM" and data[i+1][j-1]+data[i][j]+data[i-1][j+1] == "MAS":
                xmas += 1
            elif place and data[i-1][j-1]+data[i][j]+data[i+1][j+1] == "MAS" and data[i+1][j-1]+data[i][j]+data[i-1][j+1] == "SAM":
                xmas += 1
            elif place and data[i-1][j-1]+data[i][j]+data[i+1][j+1] == "SAM" and data[i+1][j-1]+data[i][j]+data[i-1][j+1] == "SAM":
                xmas += 1
    print(f"XMAS: {xmas}")