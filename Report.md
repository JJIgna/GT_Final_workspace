# An exploration of graph coloring algorithms

## Introduction

Welcome to *Title*! This is my final project for CS-318 *Graph Theory* with the goal of implementing graph coloring algorithms. This repository serves as an archive for all my work and this report serves to document that work. In this introduction I will expand on this project's goal, the structure of the repository, and the working environment I used to implement the algorithms. I will then describe the algorithms I implemented along with there implementations. Finally, I will discuss what I learned about a final class of algorithms that I did not have the time to implement. At the very end will be a list of references and an appendix containing all my code. 

### Goal

This project goal was simple, learn about graph coloring algorithms and attempt to implement some myself. In the end I implemented 3 algorithms: Recursive Largest First (RLF), Degree of SATURation (DSATUR), and TABUCOL (The paper this algorithm came from never specified it's name. My best guess is TABU COLor.). I did learn about a fourth type of algorithm call Ant Colony Optimization. These algorithms are far more complex than the three previously name and as such I did not have to implement any. I will discuss what I learned about these algorithms at the end of this report.

As a side note, I did implement Decreasing Degree. I will not be talking about it here as we learned about Decreasing Degree in class. 

### Structure Of Repository

This repository contains all work associated with this project. The three main directories are `Algorithms`, `Graphs`, and `Cytographs`:

- `Algorithms` contains Python implantations of all algorithms discussed.

- `Graphs` contains `.GraphML` files. `.GraphML` is a graph file format based on `XML`. This directory contains both files used to verify the execution of algorithms and examples on large graphs. 

- `Cytographs` contains cytograph sessions where `.GraphML` files were viewed. 

### Working Environment

#### Python

Python was chosen as the programming language for this project primarily for its ease of use. Its language-like syntax and intuitive design makes it easy to read and write. The one downside to Python is that it is not as fast as compiled languages nor does it have as fine-grained resource control as lower-level languages. However, this project is focused on learning about these algorithms and how their written descriptions are turned into code rather than producing an efficient script. Python is perfectly suited for this purpose.

#### NetworkX

Networkx is a Python library for graph and network creation and manipulation. The main features used in this project are its built-in iterators for vertices, called nodes, vertex data, such as color or degree, and adjacencies. Networkx also comes with many generators for random graphs; many of which are based on graph creation algorithms from social network theory. These are useful for testing algorithms and visualizing colored graphs. To visualize these graphs, Networkx has methods to convert a graph into a format readable by a visualization software.

#### Cytoscape

Cytoscape is an open source graph and network visualization software. For this project, Cytoscape was used to verify that algorithms colored graphs correctly and produce presentation aids. Vertices are colored using a discrete filter on a color field given to every vertex.  

## Algorithms

For each algorithms a sort history is given along with its time complexity and space complexity if provided. Following are steps with an illustrated example. Next comes notes on implementation. Include in this sections are any aspects of the implementation I found to notable or otherwise interesting. A further expansion on logic translations from English to Python and data structures used can be found in the commented code in the Appendix. Finishing are my thoughts working with the algorithm and some of graphs I colored with the algorithm.

### RFL

Recursive Largest First for RLF is a graph coloring algorithm created by Frank Thomson Leighton. According to Leighton, "the RLF algorithm, in general, requires *O*(*n^3^*) time and *O*(*n^2^*) space to color an *n* node graph." Leighton did find a best case scenario where "the RLF algorithm requires only *O*(*n^2^*) time to color graphs for which *k · e* ≈ *n^2^* where *k* is the number of colors used to color the graph, *e* is the number of edges in the graph, and *n* is the number of nodes in the graph." 

I'm not quite sure how interpret that base case however. My best guess is looking at k not as the number of colors, but as a number of sets. RLF colors a graph by constructing sets under a set of constraints. If the sets are distributed "nicely", then the algorithm would run more efficiently. Perhaps this equation, *k* · *e* ≈ *n^2^*, describes a graph with "nicely" distribute sets? I don't know how I would even prove that. The other part about this best case that confuses is how does the complexity fall by a whole power? 

#### Steps

1. Let v be the vertex of maximal degree and color it x. 
   
   1. Let C denote the set of all vertices adjacent to at least one  colored vertex and let U denote the set of all vertices adjacent to only uncolored vertices.

2. Find a vertex in set U with maximal degree to vertices in set C. Ties are broken by selecting the vertex with minimal degree in set U. Color the vertex with x as well.

3. Repeat step 2 until U is empty. 

4. Once set U is empty, repeat from step 1 on the uncolored subgraph. On every new subgraph, change x to a new color. 

5. Stop once all vertices are colored.

##### Illustrated Example

#### Implementation

My implementation follows step for step with no major deviations. There are two areas of note. 

1. To handle ties, the degree of every vertex in U with respect to C is calculated and held in a list. This list is then sorted in reverse, largest to smallest, using Python's built-in sorting method for collections. Any vertex with a degree smaller than the largest is disregarded. The remaining vertices are put through Python's `min()` function looking the smallest degree with respect to U.

2. At the start, every edge from the graph G is copied and held for later. As the algorithm runs, rather than coloring vertices in steps 1–3, they are placed into a set s. (This idea came from a different description of RFL I saw on Wikipedia where it was explained using maximal independent sets.) In step 4, the vertices in s are removed from G and added to a set *S*. After the algorithm has finished, all the vertices are within sets in *S* and G is empty. A for loop nested in an enumerated for loop is used to read the vertices back into G. The outer loop loops through the sets in *S* and the enumerated value is used to select a color from a list of colors. The inner loop loops through the vertices of some s in *S*. This colors all vertices in some s with the same color and gives every set s a different associated color. The edges are then added back into G to complete the rebuilding process.

#### Thoughts

The hardest part about implementing RLF was managing all the different sets this algorithm used. But once I got them straight, putting the steps together wasn't too difficult.

An interesting property of RLF I found while reviewing colorings is that RLF tends to color graphs very unevenly. Vertices are not evenly  distributed between different colors and often most of the vertices are in colors later in the list. 

(examples images)

I'm not quite sure what could be causing this. My only guess comes from the fact that the colorings where is this most prevalent in on graphs with a lot of vertices of high density. Early in the algorithm there are a lot of adjacent vertices, so the sets are small. But later on, there are less big degrees and thus less adjacencies. So, set become bigger and more vertices are the same color.

#### Colored graphs

### DSATUR

DSATUR was created by Daniel Brélaz in 1979. DSATUR is called as such because is used the degree of saturation to decided which vertex to color next. A vertex's degree of saturation, or saturation degree, is the number of unique color's adjacent to that vertex. 

(image used for example)

Brélaz found the time complexity of DSATUR to be *O*(*n^2^*).

#### Steps

1. Color the vertex of maximal degree with the first color.

2. Choose the vertex of maximal degree of saturation. Break ties by choosing the vertex of maximal degree in the uncolored subgraph.

3. Color the chosen vertex with the smallest possible color (earliest in list).

4. If the graph is colored, stop. Otherwise, return to step 2.

##### Illustrated Example

#### Implementation

I implemented DSATUR follows the steps very closely. To cut down on the numbers of checks that have to be made on average, I did implement DSATUR using two sets: C and N. C contains all colored vertices and N contains the neighbors of all colored vertices. By using these two sets, the number of different checks and variable calls is cut down.

Before even computing degree of saturation, we know that only the vertices in N need to be considered because they are the only vertices that could have a degree of saturation. This avoids having to check every vertex every time we reach step 2. 

While computing degree of saturation, instead of check if an adjacent vertex a of vertex v in N is colored, we can simple check if a is in the set C. This skips a variable call and check for every adjacencies of vertices in N.

This changes do not change the the time-complexity. But my guess is that they do improve the average running time. Especially in big graphs of low edges counts. 

#### Thoughts

DSATUR reminds me a lot of Decreasing Degree. In fact, I used the same coloring picking loop in each. I did have one example where DSATUR out preformed Decreasing Degree by coloring the same graph in fewer colors. 

(image examples)

This could have been a fluke, or DSATUR could be a more accurate coloring algorithm than Decreasing Degree (accuracy measured by closeness to chromatic color). 

DSATUR is also another algorithm that shows graph colorings is all about big degrees. 

#### Colorings

### TABUCOL

TABUCOL was created by A. Hertz and D. de Warre in 1987. It uses the concept of a Tabu Search to color a graph. A Tabu Search is a way of search through a solution to approach an optimal solution. 

It starts with some solution s. From s you generate a set of neighboring solutions. A neighboring solution s' of s is one where one element of the solution has been changed. For example, let vertex v in G be colored red. The neighboring solution G' would have v be colored blue. Once these neighboring sets have been calculated, the neighbor with the best score is chosen as the next s. This then repeats until either a max number of iteration is hit or a solution satisfying a set condition is found.

Specifically for TABUCOL, s is defined as a set of vertex partitions {*V~1~*, *V~2~*, *V~3~*, ... *V~k~*,}. Scores, f(s), are calculated by counting the number of edges whose endpoints are in the same partition, meaning they have the same color. To generate a neighbor s', some vertex v is recolored. To explain using the partitions; if v was color i and is now color j, v is removed from *V~i~*, added to *V~j~* and all other partitions remind unchanged. The goal of the algorithm is to find some solution where f(s) = 0. 

A time complexity was not given in the original paper.

#### Steps



## Ant Colony Optimization

### Definition

Ant Colony Optimization (ACO) is a metaheuristic technique that uses the foraging behavior of ants to solve problems. Simulated ants move through a graph and do some kind of work. As they move, they leave pheromones on the paths they take. These pheromones influence the behavior of subsequent ants. Ants are more liked to take a path with pheromones. It is the interplay between pheromone strengths and other weighted aspects of the problem that enables ACO to find solutions.

## References

[1] Malika Bessedik, Rafik Laib, Aissa Boulmerka, and Habiba Drias, "Ant Colony System for Graph Coloring Problem," in *Int. Conf. Comput. Intell. Model., Control and Automat., and Int. Conf. Intell. Agents, Wen Technol. and Internet Commerce*, 2005, doi: 10.1109/CIMCA.2005.1631360.

[2] Frank Thomson Leighton, "A Graph Coloring Algorithm for Large Scheduling Problems," *J Res Natl Bur Stand*, vol. 84, no. 6, pp. 489-506, Nov/Dec, 1979, doi:10.6028/jres.084.024.



Notes:

no citations, just list an

examples pictures and make concrete

more notes on implementations 

go make clearer comments
