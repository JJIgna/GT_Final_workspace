"""
DSATUR IMPLEMENTATION
Jai-Jai Ignac
"""
import networkx as nx


def DSATUR(G: nx.Graph, name: str, path: str, colors: list[str]):
    # initialize colored set of vertices C
    C = set() 

    # select and color the vertex of maximal degree, v1
    v1 = max(set(G), key=lambda n: G.degree[n])
    G.nodes[v1]["color"] = colors[0]
    C.add(v1)

    # set of vertices with colored neighbors
    N = set()

    # update to contain all neighbors of v1
    N |= set(G[v1])

    # if N is empty, then all vertices are colored 
    while(len(N) > 0):
        candidates = []

        # choose vertex of maximal saturation degree 
        # for all vertices v in n
        for v in N:
            dsat = set()
            # add colors of v's adjacencies to dsat 
            for a in (set(G[v]) & C):
                dsat.add(G.nodes[a]["color"])
            # sets can only contain one of each item
            # dsat set therefore only contains 
            # one instance of each color encountered

            # take the length of dsat to find the number of
            # unique colors adjacent to v
            candidates.append([v,len(dsat)])
            # candidate list contains tuples: (vertex, degree of saturation)

        # sort candidate list using the degree of saturation
        # order list is descending order
        candidates.sort(reverse=True, key=lambda x: x[1])

        # remove non ties
        for c in candidates.copy():
                    # if the degree of saturation does not equal
                    # the maximal found, remove it from candidates
                    if c[1] != candidates[0][1]:
                        candidates.remove(c)
            
        # break ties with maximal degree in uncolored subgraph
        for v in candidates:
            # degree in uncolored subgraph = |(neighbors of v set difference vertices of C)|
            v[1] = len(set(G[v[0]]) - C)
            # reuse candidates and override dsat 
            # because we know that candidates has vertices of max degree of saturation

        # no further ties breaks described
        # just use max on degree
        v = max(candidates, key=lambda x: x[1])[0]  # this final tuple access 
                                                    # is to get the vertex only

        # choose lowest color
        # for each color in list
        for c in colors:
            found = False
            # check if a neighbor has that color
            for a in set(G[v]) & C:
                if c != G.nodes[a]["color"]:
                    # if it doesn't, move to next neighbor
                    found = False
                    continue
                else:
                    # if it does, color is found, stop iteration
                    found = True
                    break
            if found: 
                # color was found, move on to next color
                continue
            else:
                # color not found, color vertex with color
                G.nodes[v]["color"] = c
                break

        #add new colored vertex to C
        C.add(v)

        # remove v from N
        N.remove(v)

        # add to N the uncolored adjacencies of v
        N |= (set(G[v]) - C)

    # export colored graph as format readable by cytoscape
    nx.write_graphml(G, path = f"{path}/DSATUR{name}.graphml")