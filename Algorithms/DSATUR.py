import networkx as nx


def DSATUR(G: nx.Graph, name: str, path: str, colors: list[str]):
    # intialize colored set of vertices c
    C = set() 

    # select and color vertex of maximal degree, v1
    v1 = max(set(G), key=lambda n: G.degree[n])
    G.nodes[v1]["color"] = colors[0]
    C.add(v1)

    # set of vertices with colored neighboors
    N = set()
    N |= set(G[v1])

    # if N is empty, then all vertices are colored for G is connected. 
    while(len(N) > 0):
        # choose vertex of maximal saturation degree   
        #   for a in c of v in n: count unique colors
        canidates = []
        for v in N:
            dsat = set()
            for a in (set(G[v]) & C):
                dsat.add(G.nodes[a]["color"])
            #   add to canidate set t 
            canidates.append([v,len(dsat)])
        canidates.sort(reverse=True, key=lambda x: x[1])
        # remove non ties
        for c in canidates.copy():
                    if c[1] != canidates[0][1]:
                        canidates.remove(c)
        #   (break ties with maximal degree in uncolored subgraph)
        #        degree in uncolored subgraph = |nieghbors of v - vertices in C|
        # reuse canidates and override dsat becuase we know that canidates has vertices of max dsat
        for v in canidates:
            v[1] = len(set(G[v[0]]) - C)
        v = max(canidates, key=lambda x: x[1])[0]
        # choose lowest color
        for c in colors:
            found = False
            for a in set(G[v]) & C:
                if c != G.nodes[a]["color"]:
                    found = False
                    continue
                else:
                    found = True
                    break
            if found:
                continue
            else:
                G.nodes[v]["color"] = c
                break
        C.add(v)
        N.remove(v)
        N |= (set(G[v]) - C)
    # stop once all are colored, repeat selection step otherwise

    nx.write_graphml(G, path = f"{path}/DSATUR{name}.graphml")
