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

# generte graph
G: nx.Graph
G = nx.random_regular_graph(3, 10)

# save edges
E = set()
for e in G.edges():
    E.add(e)

S = set()

for n in G:
    S.add(tuple(G.nodes(data="color")))

for n in S:
    i = randint(0,10)
    n[1] = colors[i]

print(S)

# alg
# intialize

# generate max indep set
# give color
# add to set(set)
# remove from graph
# repeat until no verts left

# build new graph
# initialize
g = nx.Graph()

# add nodes

g.add_edges_from(E)

# write to graphml
