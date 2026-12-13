"""
Main
Jai-Jai Ignac
This file is used to run DSATUR, RLF, and DeDe all on the same graph
"""

import networkx as nx
from dedegnx import Decreasing_Degree
from DSATUR import DSATUR
from RLFnx import RLF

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
    "gold",
    "lilac",
]

# initialize graph
G = nx.dense_gnm_random_graph(163, 2215)

# name graph using generator inputs
name = "163p2215qD"

# path to appropriate directory
path = ""

# pass arguments to algorithms
Decreasing_Degree(G, name, path, colors)
DSATUR(G, name, path, colors)
RLF(G, name, path, colors)
