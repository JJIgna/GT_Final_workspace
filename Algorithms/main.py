from dedegnx import Decreasing_Degree
from DSATUR import DSATUR
from RFLnx import RFL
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

G = nx.powerlaw_cluster_graph(300, 5, .02)

name = "power300n5m02p"

path = "../graphs/presentation"

Decreasing_Degree(G, name, path, colors)
DSATUR(G, name, path, colors)
RFL(G, name, path, colors)