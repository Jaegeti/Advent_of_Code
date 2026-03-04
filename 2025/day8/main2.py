from math import sqrt

def read_file():
    with open("2025/day8/input.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        row2 = row.strip().split(",")
        row3 = []
        for value in row2:
            row3.append(int(value))
        data.append(row3)
    return data

def get_last_boxes(data):
    uns_distances = []
    for i, pos in enumerate(data):
        for j, pos2 in enumerate(data[i+1:]):
            j += i+1
            uns_distances.append([sqrt((pos[0]-pos2[0])**2 + (pos[1]-pos2[1])**2 + (pos[2]-pos2[2])**2), (i,j)])
    distances = sorted(uns_distances)
    connections = []
    for i in range(len(distances)):
        connections.append([distances[i][1][0], distances[i][1][1]])
        for j in [distances[i][1][0], distances[i][1][1]]:
            circuits = []
            contain = []
            not_contain = []
            for k, connection in enumerate(connections):
                if j in connection:
                    contain.append(connections[k])
                else:
                    not_contain.append(connections[k])
            circuit = set()
            for connection in contain:
                for pos in connection:
                    circuit.add(pos)
            if not circuit == set():
                circuits.append(list(circuit))
            circuits.extend(not_contain)
            connections = circuits
        if len(circuits) == 1 and len(circuits[0]) == len(data):
            last_boxes = [data[distances[i][1][0]], data[distances[i][1][1]]]
            break
    return last_boxes

if __name__ == "__main__":
    data = read_file()
    last_boxes = get_last_boxes(data)
    last_boxes_prod = last_boxes[0][0] * last_boxes[1][0]
    print(f"Last Boxes Product: {last_boxes_prod}")