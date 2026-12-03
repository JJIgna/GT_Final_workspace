import networkx as nx


def RFL(G: nx.Graph, name: str, path: str, colors: list[str]):
    # save edges
    E = set()
    for e in G.edges():
        E.add(e)


    # alg
    # initialize
    S = set()
    V = set(G)

    while len(V) > 0:
        # initialize
        s = set()

        # generate max indep set
        # initial set up
        v1 = max(V, key=lambda n: G.degree[n])
        s.add(v1)
        U2 = set(G[v1])
        U1 = (set(G) - s) - U2

        while len(U1) > 0:
            canidates = []
            # find canidates for max idep set
            # find number of neighbors in U2 for all v in U1
            for v in U1:
                canidates.append((v, len(set(G[v]) & U2)))
            # sort by number of neighbors
            canidates.sort(reverse=True, key=lambda x: x[1])
            # remove all less than max / find possible ties
            for c in canidates.copy():
                if c[1] != canidates[0][1]:
                    canidates.remove(c)
            # break tie and add new vertex
            c = min(canidates, key=lambda x: len(set(G[x[0]]) & U1))
            s.add(c[0])
            U2 |= set(G[c[0]])
            U1 -= U2 | {c[0]}

        # add to set(set)
        S.add(tuple(s))

        # remove from graph
        V -= s
        G.remove_nodes_from(s)

    # repeat until no verts left

    # rebuild colored graph
    # add nodes

    for c, s in enumerate(S):
        for v in s:
            G.add_node(v, color=colors[c])

    # add edges
    G.add_edges_from(E)

    # write to graphml
    nx.write_graphml(G, path = f"{path}/RFL{name}.graphml")
