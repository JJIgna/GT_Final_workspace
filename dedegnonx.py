# graph, entry is vertex, [color, set of adjacencies, degree]
graph = {
    "A": ["", {"B", "C", "D", "E"}, 4],
    "B": ["", {"A", "C", "D", "E"}, 4],
    "C": ["", {"A", "B", "D", "E"}, 4],
    "D": ["", {"A", "B", "C", "E"}, 4],
    "E": ["", {"A", "B", "C", "D"}, 4],
}

colors = ["r", "b", "g", "y", "p", "o"]

uncolored = {"A", "B", "C", "D", "E"}

while len(uncolored) > 0:
    # pick uncolored vertex of greatest degree
    v = max(uncolored, key=lambda g: graph[g][2])

    while True:
        # colored it possible color
        for c in colors:
            found = False
            for a in graph[v][1] - uncolored:
                if c != graph[a][0]:
                    found = False
                    continue
                else:
                    found = True
                    break
            if found:
                continue
            else:
                graph[v][0] = c
                break

        uncolored.remove(v)
        # move to uncolored neighboor of great degree
        if not graph[v][1] & uncolored:
            break
        else:
            v = max(graph[v][1] & uncolored, key=lambda g: graph[g][2])
    # repeat

print(graph)
