from math import sqrt

def read_file():
    with open("day8/test.txt") as file:
        data_l = file.readlines()
    data = []
    for row in data_l:
        row2 = row.strip().split(",")
        row3 = []
        for value in row2:
            row3.append(int(value))
        data.append(row3)
    return data

def get_circuits(data):
    pairs = 10
    connections = []
    distances = {}
    for i, pos in enumerate(data):
        for j, pos2 in enumerate(data[i+1:]):
            j += i+1
            distances[(i,j)] = sqrt((pos[0]-pos2[0])**2 + (pos[1]-pos2[1])**2 + (pos[2]-pos2[2])**2)
    for i in range(pairs):
        small_dist = [min(distances), distances[min(distances)]]
        for poses, distance in zip(distances, distances.values()):
            if distance < small_dist[1]:
                small_dist[0] = poses
                small_dist[1] = distance
        connections.append([small_dist[0][0], small_dist[0][1]])
        distances.pop((small_dist[0][0], small_dist[0][1]))
    circuits = connections
    changes = True
    #while changes == True:
    for i in range(10):
        print(circuits)
        changes = False
        circuits2 = []
        skip = []
        for i in range(len(data)):
            if i not in skip:
                circuit2 = set()
                for circuit in circuits:
                    if i in circuit:
                        for pos in circuit:
                            circuit2.add(pos)
                        # if len(circuit2) > len(circuit):
                        #     for pos in circuit:
                        #         skip.append(pos)
                if not circuit2 == set():
                    circuits2.append(list(circuit2))
        if circuits == circuits2:
            changes = True
        else:
            circuits = circuits2
    print(circuits)

    # changes = True
    # while changes == True:
    #     changes = False
    #     circuits2 = []
    #     for i, connection in enumerate(circuits[::2]):
    #         changed = False
    #         for connection2 in circuits[i+1:]:
    #             for pos in connection:
    #                 if pos in connection2:
    #                     circuit = set(connection + connection2)
    #                     circuits2.append(circuit)
    #                     changes = True
    #                     changed = True
    #                     break
    #         if changed == False:
    #             circuits2.append(connection)
    #     circuits = []
    #     for circuit in circuits2:
    #         circuits.append(list(circuit))
    #     changed = True
    #     while changed == True:
    #         changed = False
    #         for i, circuit in enumerate(circuits):
    #             if circuit in circuits[:i] or circuit in circuits[i+1:]:
    #                 circuits.remove(circuits[i])
    #                 changed = True
    #     print(circuits)
    circuit_lens = []
    for circuit in circuits:
        circuit_lens.append(len(circuit))
    return circuit_lens

if __name__ == "__main__":
    data = read_file()
    circuits = get_circuits(data)
    larg_circ = 0
    for i, circuit in enumerate(circuits):
        larg_circ += circuit
        if i == 2:
            break
    print(f"Largest Circuits Sum: {larg_circ}")