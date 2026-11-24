import networkx as nx

# g is K_5
graph: nx.Graph
graph = nx.powerlaw_cluster_graph(100,15,.4)

colors = ["red", "blue", "green", "yellow", "purple", "orange", "brown", "black", "pink", "sky", "lime"]

# initialize uncolored set
uncolored = set(graph)

neighboors = set(graph[1])


while len(uncolored) > 0:
    # pick uncolored vertex of greatest degree
    v = max(uncolored, key=lambda n: graph.degree[n])

    while True:
        # colored it possible color
        for c in colors:
            found = False
            for a in set(graph[v]) - uncolored:
                if c != graph.nodes[a]["color"]:
                    found = False
                    continue
                else:
                    found = True
                    break
            if found:
                continue
            else:
                graph.nodes[v]["color"] = c
                break

        uncolored.remove(v)
        # move to uncolored neighboor of great degree
        if not set(graph[v]) & uncolored:
            break
        else:
            v = max(uncolored, key=lambda n: graph.degree[n])
    # repeat

for n in graph:
    graph.nodes[n]["deg"] = graph.degree[n]

nx.write_graphml(graph, path = "./graphs/power4000n256m8p.GraphML")