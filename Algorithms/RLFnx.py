"""
RLF IMPLEMENTATION
Jai-Jai Ignac
"""

import networkx as nx


def RLF(G: nx.Graph, name: str, path: str, colors: list[str]):
    # save edges
    E = set()
    for e in G.edges():
        E.add(e)

    # alg
    # initialize

    # set of colored sets
    S = set()

    # vertex set of G
    V = set(G)

    # if G is empty, then all vertices have been colored
    while len(V) > 0:
        # initialize colored set
        s = set()

        # generate max independent set
        
        # find vertex of maximal degree, v1
        v1 = max(V, key=lambda n: G.degree[n])
        # v1 is the first colored vertex
        s.add(v1)

        # set U2 is all uncolored vertices 
        # adjacent to a colored vertex
        # add all neighbors of v1
        U2 = set(G[v1])

        # set U1 is all uncolored vertices 
        # adjacent to only uncolored vertices
        U1 = (V - s) - U2

        while len(U1) > 0: # while U1 not empty
            candidates = []
            # find candidates for max independent set 

            # find number of neighbors in U2 for all v in U1
            for v in U1:
                # add to candidate tuple(vertex v, neighbors of v 
                #                                   intersect vertices in U2)
                candidates.append((v, len(set(G[v]) & U2)))

            # sort by degree with respect to U2
            # put in descending order
            candidates.sort(reverse=True, key=lambda x: x[1])

            # remove all less than max / find possible ties
            for c in candidates.copy():
                # if degree is not equal to max found
                # remove from candidates
                if c[1] != candidates[0][1]:
                    candidates.remove(c)

            # break tie by select vertex with minimal degree with respect to U1
            #                                    (neighbors of v intersect U1) 
            c = min(candidates, key=lambda x: len(set(G[x[0]]) & U1))[0]    # final tuple access
                                                                            # to get only vertex
            # add chosen vertex to colored set
            s.add(c)

            # updated U2 with neighbors of chosen vertex
            U2 |= set(G[c])

            # remove from U1 vertices in U2 
            # and the newly colored vertex
            U1 -= U2 | {c}

        # add colored set to S
        S.add(tuple(s))

        # remove the graph the colored vertices
        V -= s
        G.remove_nodes_from(s)

    # rebuild colored graph

    # add nodes back to G
    # for every colored set s in S
    for c, s in enumerate(S):
        # for every vertex in s 
        for v in s:
            # color vertex v based on its set
            G.add_node(v, color=colors[c])

    # add edges
    G.add_edges_from(E)

    # export colored graph as format readable by cytoscape
    nx.write_graphml(G, path=f"{path}/RFL{name}.graphml")
