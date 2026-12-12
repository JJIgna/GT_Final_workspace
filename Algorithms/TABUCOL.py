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

    #   random coloring, using numbers as colors for now
    for n in G:
        G.nodes[n]["color"] = randint(1, k)

    # starting f(s)
    fs = 0
    for e in G.edges():
        if G.nodes[e[0]]["color"] == G.nodes[e[1]]["color"]:
            fs += 1
    #   start with empty tabu list T

    nbiter = 0

    # main loop
    while nbiter < nbmax:
        #   generate neighbors
        neighbors = []
        for i in range(rep):
            # making neighbor as copy of G
            s_prime = G.copy()

            # selecting random vertex x
            x = randint(0, len(s_prime.nodes()) - 1)

            # selecting random new color,
            # while loop to make sure random color is not color of x
            i: int
            while True:
                i = randint(1, k)
                if i != s_prime.nodes[x]["color"]:
                    break
            s_prime.nodes[x]["color"] = i

            # finding fs of neighbor
            fs_prime = 0
            for e in s_prime.edges():
                if s_prime.nodes[e[0]]["color"] == s_prime.nodes[e[1]]["color"]:
                    fs_prime += 1

            # check for early stop
            if fs_prime < fs:
                # if in T but better than A(z), keep
                if (x, i) in T:
                    neighbors.append((s_prime, fs_prime, x, i))
                # else and better than f(s), stop generation
                else:
                    neighbors.append((s_prime, fs_prime, x, i))
                    break
            # otherwise, add it to neighbors
            neighbors.append((s_prime, fs_prime, x, i))
        # select best neighbor
        best = max(neighbors, key=lambda x: x[1])

        # update fs to new best
        fs = best[1]

        #   update T
        if len(T) == 7:
            T.pop()
        T.insert(0, (best[2], best[3]))

        #   set s to best neighbor
        G = best[0]

        #   update counter
        nbiter += 1

        #   check if f(s) = 0, if so break
        if fs == 0:
            break

    # if f(s) = 0, return coloring
    if fs == 0:
        for n in G:
            G.nodes[n]["color"] = colors[G.nodes[n]["color"] - 1]
            nx.write_graphml(G, path="../graphs/tabu/tabutest1.graphml")
        return 0
    else:
        return 1
    # else, return failure


if __name__ == "__main__":
    g = nx.random_regular_graph(3, 10)
    c = TABUCOL(3, 1000, 2000, g)
    count = 1
    while c == 1:
        c = TABUCOL(3, 1000, 2000, g)
        count += 1
    print(f"coloring found in {count}")
