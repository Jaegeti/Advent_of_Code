def read_file():
    with open("day7/test.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        data.append(row.strip())
    return data

def get_timelines(data):
    timelines = 0
    possible_splits = int((len(data)-2)/2)
    width = len(data[0])
    start = int((width-1)/2)
    binary_route = [0 for i in range(possible_splits)]
    end = False
    while end == False:
        if binary_route == [1 for i in range(possible_splits)]:
            end = True
        else:
            pos = start
            splits = 0
            for row in data[2::2]:
                if row[pos] == "^":
                    if binary_route[splits] == 0:
                        pos -= 1
                        splits += 1
                    elif binary_route[splits] == 1:
                        pos += 1
                        splits += 1
            change = 1+possible_splits - splits
            bin_str = ""
            for value in binary_route:
                bin_str += str(value)
            dec_route = int(bin_str, 2)
            new_dec_route = dec_route + change
            new_bin_str = format(new_dec_route, "b")
            binary_route = []
            for i in range(possible_splits):
                if len(new_bin_str) < possible_splits-i:
                    binary_route.append(0)
                else:
                    binary_route.append(int(new_bin_str[i-possible_splits+len(new_bin_str)]))
            print(binary_route)
        timelines +=1
    return timelines

if __name__ == "__main__":
    data = read_file()
    timelines = get_timelines(data)
    print(f"Timelines: {timelines}")