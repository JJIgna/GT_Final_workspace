# How Ants Color Graphs: An exploration of an Ant Colony heuristic solution to the graph coloring problem and other algorithms

## Introduction

Welcome to How Ants Color Graphs! This repository is for my final project in Graph Theory. The goal of this project is to follow the paper *Ant Colony System for Graph Coloring Problem* by Bessedik et al. and implement the algorithms discussed. The ultimate goal is to implement the ant colony algorithms described in the paper.

### Structure Of Repository

This repository contains all work associated with this project. The three main directories are `Algorithms`, `Graphs`, and `Cytographs`:

- `Algorithms` contains Python implantations of all algorithms discussed.

- `Graphs` contains `.GraphML` files. `.GraphML` is a graph file format based on `XML`. This directory contains both files used to verify the execution of algorithms and examples on large graphs. 

- `Cytographs` contains cytograph sessions where `.GraphML` files were viewed. 

### Ant Colony Optimization

According to [1], Ant Colony Optimization (ACO) is a metaheuristic technique that uses the foraging behavior of ants to solve problems. Simulated ants move through a graph and do some kind of work. As they move, they leave pheromones on the paths they take. These pheromones influence the behavior of subsequent ants. Ants are more liked to take a path with pheromones. It is the interplay between pheromone strengths and other weighted aspects of the problem that enables ACO to find solutions. 

### Paper

*Ant Colony System for Graph Coloring Problem*[1] by Bessedik et al. is this project's catalyst. Its aim is to find a new hybrid solution to the Graph Coloring Problem using ant colony solutions along with other well-known graph coloring algorithms. It follows two strategies: a construction strategy and an improvement strategy. The construction strategy uses a constructive algorithm, such as RFL or DSATUR, influenced by ant colony behavior. The improvement strategy takes solutions and improves them using Tabu Search.  

### Working Environment

#### Python

Python was chosen as the programming language for this project primarily for its ease of use. Its language-like syntax and intuitive design makes it easy to read and write. The one downside to Python is that it is not as fast as compiled languages nor does it have as fine-grained resource control as lower-level languages. However, this project is focused on learning about these algorithms and how their written descriptions are turned into code rather than producing an efficient script. Python is perfectly suited for this purpose.

#### NetworkX

Networkx is a Python library for graph and network creation and manipulation. The main features used in this project are its built-in iterators for vertices, called nodes, vertex data, such as color or degree, and adjacencies. Networkx also comes with many generators for random graphs; many of which are based on graph creation algorithms from social network theory. These are useful for testing algorithms and visualizing colored graphs. To visualize these graphs, Networkx has methods to convert a graph into a format readable by a visualization software.

#### Cytoscape

Cytoscape is an open source graph and network visualization software. For this project, Cytoscape was used to verify that algorithms colored graphs correctly and produce presentation aids. Vertices are colored using a discrete filter on a color field given to every vertex.  

## Algorithms

### RFL

Recursive Largest First for RFL is a graph coloring algorithm created by Frank Thomson Leighton[2] in 1979 and published in the Journal of Research of the National Institute of Standards and Technology. According to Leighton[2], "the RLF algorithm, in general, requires *O*(*n^3^*) time and *O*(*n^2^*) space to color an *n* node graph... However, the RLF algorithm requires only *O*(*n^2^*) time to color graphs for which *k · e* ≈ *n^2^* where *k* is the number of colors used to color the graph, *e* is the number of edges in the graph, and *n* is the number of nodes in the graph."

#### Steps

1. Let v be the vertex of maximal degree and color it x. 
   
   1. Let C denote the set of all vertices adjacent to at least one  colored vertex and let U denote the set of all vertices adjacent to only uncolored vertices.

2. Find a vertex in set U with maximal degree to vertices in set C. Ties are broken by selecting the vertex with minimal degree in set U. Color the vertex with x as well.

3. Repeat step 2 until U is empty. 

4. Once set U is empty, repeat from step 1 on the uncolored subgraph. On every new subgraph, change x to a new color. 

5. Stop once all vertices are colored.

#### Implementation

My implementation follows step for step with no major deviations. There are two areas of note. 

1. To handle ties, the degree of every vertex in U with respect to C is calculated and held in a list. This list is then sorted in reverse, largest to smallest, using Python's built-in sorting method for collections. Any vertex with a degree smaller than the largest is disregarded. The remaining vertices are put through Python's `min()` function looking the smallest degree with respect to U.

2. At the start, every edge from the graph G is copied and held for later. As the algorithm runs, rather than coloring vertices in steps 1–3, they are placed into a set s. (This idea came from a different description of RFL I saw on Wikipedia where it was explained using maximal independent sets.) In step 4, the vertices in s are removed from G and added to a set *S*. After the algorithm has finished, all the vertices are within sets in *S* and the G is empty. A for loop nested in an enumerated for loop is used to read the vertices back into G. The outer loop loops through the sets in *S* and the enumerated value is used to select a color from a list of colors. The inner loop loops through the vertices of some s in *S*. This colors all vertices in some s with the same color and gives every set s a different associated color. The edges are then added back into G to complete the rebuilding process.

## References

[1] Malika Bessedik, Rafik Laib, Aissa Boulmerka, and Habiba Drias, "Ant Colony System for Graph Coloring Problem," in *Int. Conf. Comput. Intell. Model., Control and Automat., and Int. Conf. Intell. Agents, Wen Technol. and Internet Commerce*, 2005, doi: 10.1109/CIMCA.2005.1631360.

[2] Frank Thomson Leighton, "A Graph Coloring Algorithm for Large Scheduling Problems," *J Res Natl Bur Stand*, vol. 84, no. 6, pp. 489-506, Nov/Dec, 1979, doi:10.6028/jres.084.024.

Notes:



no citations, just list an

examples pictures and make concrete

more notes on implementations 

go make clearer comments
