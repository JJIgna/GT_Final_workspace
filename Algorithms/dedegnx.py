import networkx as nx


def Decreasing_Degree(graph: nx.Graph, name: str, path: str, colors: list[str]):
    # initialize uncolored set
    uncolored = set(graph)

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

    nx.write_graphml(graph, path = f"{path}/DeDe{name}.GraphML")
