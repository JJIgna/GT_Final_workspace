"""
TABUCOL IMPLEMENTATION
Jai-Jai Ignac
"""

from random import randint

import networkx as nx

colors = [
    "red",
    "blue",
    "green",
    "yellow",
    "purple",
    "orange",
    "brown",
    "black",
    "pink",
    "sky",
    "lime",
]


def TABUCOL(k: int, rep: int, nbmax: int, G: nx.Graph):
    # initialization
    T = []
    # start with empty tabu list T

    # random coloring, using numbers as colors for now
    for n in G:
        G.nodes[n]["color"] = randint(1, k)

    # starting f(s)
    fs = 0
    # for edges in G
    for e in G.edges():
        # if both endpoints are in the same partition / are the same color
        if G.nodes[e[0]]["color"] == G.nodes[e[1]]["color"]:
            fs += 1

    # iteration counter
    nbiter = 0

    # set of k colors, used to assists in picking a new color
    color_set = set()
    # range is not inclusive of end
    # add one to make sure all values 1-k inclusive are present
    for i in range(1, k + 1):
        color_set.add(i)

    # main loop
    while nbiter < nbmax:
        #   generate neighbors
        neighbors = []

        # while the wanted number of neighbor has been generated
        while len(neighbors) < rep:
            # make a copy of G to augment into a neighbor
            s_prime = G.copy()

            # selecting random vertex x
            x = randint(0, len(s_prime.nodes()) - 1)

            # selecting random new color
            # make copy of color_set
            valid_color = color_set.copy()
            # remove current color of x
            valid_color.remove(s_prime.nodes[x]["color"])
            # select random color from remaining set
            new_color = valid_color.pop()

            # old color is used to make tabu move
            # vertex x should not return to its old color
            old_color = s_prime.nodes[x]["color"]
            s_prime.nodes[x]["color"] = new_color

            # finding fs of neighbor
            fs_prime = 0
            for e in s_prime.edges():
                if s_prime.nodes[e[0]]["color"] == s_prime.nodes[e[1]]["color"]:
                    fs_prime += 1

            # check if tabu
            if (x, new_color) in T:
                # check if it reaches aspiration
                if fs_prime < fs:
                    # if so, considered a normal move
                    # neighbors contains (neighbor graph, score, vertex changed, old color of vertex)
                    neighbors.append((s_prime, fs_prime, x, old_color))

                else:
                    # if not, move is still tabu
                    # do not add to neighbors
                    # continue to generate neighbors
                    continue

            # if not tabu, check for early stop
            if fs_prime < fs:
                # if so, break iteration
                neighbors.append((s_prime, fs_prime, x, old_color))
                break

            # otherwise, add it to neighbors and keep iterating
            neighbors.append((s_prime, fs_prime, x, old_color))

        # select best neighbor using min score
        best = min(neighbors, key=lambda x: x[1])

        # set s to best neighbor
        G = best[0]

        # update fs to new best
        fs = best[1]

        # update T with new tabu move
        # if T is full
        if len(T) == 7:
            # remove oldest move
            T.pop()
        # insert new tabu move at the front
        T.insert(0, (best[2], best[3]))

        # update counter
        nbiter += 1

        # check if f(s) = 0
        if fs == 0:
            # if so, valid coloring found
            # end early
            break

    # if f(s) = 0, return coloring
    if fs == 0:
        # for each vertex in G
        for n in G:
            # convert the numerical coloring to color from list
            G.nodes[n]["color"] = colors[G.nodes[n]["color"] - 1]
            # export colored graph as format readable by cytoscape
            nx.write_graphml(G, path="../graphs/tabu/tabutest3.graphml")
        return 0 
    else:
        return 1
    # else, return failure


if __name__ == "__main__":
    g = nx.dense_gnm_random_graph(30, 50)
    c = TABUCOL(7, 150, 350, g)
    if c == 0:
        print("coloring found")
    else:
        print("none found")
