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

def get_circuits(data, pairs):
    uns_distances = []
    for i, pos in enumerate(data):
        for j, pos2 in enumerate(data[i+1:]):
            j += i+1
            uns_distances.append([sqrt((pos[0]-pos2[0])**2 + (pos[1]-pos2[1])**2 + (pos[2]-pos2[2])**2), (i,j)])
    distances = sorted(uns_distances)
    connections = []
    for distance in distances[:pairs]:
        connections.append([distance[1][0], distance[1][1]])
    for i in range(len(data)):
        circuits = []
        contain = []
        not_contain = []
        for j, connection in enumerate(connections):
            if i in connection:
                contain.append(connections[j])
            else:
                not_contain.append(connections[j])
        circuit = set()
        for connection in contain:
            for pos in connection:
                circuit.add(pos)
        if not circuit == set():
            circuits.append(list(circuit))
        circuits.extend(not_contain)
        connections = circuits
    circuit_lens = []
    for circuit in circuits:
        circuit_lens.append(len(circuit))
    sort_circuit_lens = sorted(circuit_lens, reverse=True)
    return sort_circuit_lens

if __name__ == "__main__":
    data = read_file()
    pairs = 1000
    circuits = get_circuits(data, pairs)
    larg_circ = 1
    for i, circuit in enumerate(circuits):
        larg_circ *= circuit
        if i == 2:
            break
    print(f"Largest Circuits Product: {larg_circ}")