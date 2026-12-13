# An exploration of graph coloring algorithms

## Introduction

This is my final project for CS-318 *Graph Theory* with the goal of implementing graph coloring algorithms. This repository serves as an archive for all my work and this report serves to document that work. In this introduction I will expand on this project's goal, the structure of the repository, and the working environment I used to implement the algorithms. I will then describe the algorithms I implemented along with there implementations. Finally, I will discuss what I learned about a final class of algorithms that I did not have the time to implement. At the very end will be a list of references and an appendix containing all my code. 

### Goal

This project goal was simple, learn about graph coloring algorithms and attempt to implement some myself. In the end I implemented 3 algorithms: Recursive Largest First (RLF), Degree of SATURation (DSATUR), and TABUCOL (The paper this algorithm came from never specified it's name. My best guess is TABU COLor.). I did learn about a fourth type of algorithm call Ant Colony Optimization. These algorithms are far more complex than the three previously name and as such I did not have to implement any. I will discuss what I learned about these algorithms at the end of this report.

As a side note, I did implement Decreasing Degree. I will not be talking about it here as we learned about Decreasing Degree in class. 

### Structure Of Repository

This repository contains all work associated with this project. The three main directories are `Algorithms`, `Graphs`, and `Cytographs`:

- `Algorithms` contains Python implantations of all algorithms discussed.

- `Graphs` contains `.GraphML` files. `.GraphML` is a graph file format based on `XML`. This directory contains both files used to verify the execution of algorithms and examples on large graphs. 

- `Cytographs` contains cytograph sessions where `.GraphML` files were viewed. 

All other files are used for either version control or package management.    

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

I'm not quite sure how interpret that base case however. My best guess is looking at k not as the number of colors, but as a number of sets. RLF colors a graph by constructing sets under a set of constraints. If the sets are distributed "nicely", then maybe the algorithm would run more efficiently. Perhaps this equation, *k* · *e* ≈ *n^2^*, describes a graph with "nicely" distribute sets? I don't know how I would even prove that. The other part about this best case that confuses is how does the complexity fall by a whole power? 

Either way, here two graphs would satisfy the *O*(*n^2^*) constraint. A (10,20) graph colored in 5 colors. A (94,705) graph colored in 12 colors. A (163,2215) graph colored in 12 colors. I tried to generated these graph with these colorings, however, I can not control how many colors RLF uses. In all three cases I could not generated these exact graphs. In fact, RLF always found better colorings. For the (10,20) it found a 3 coloring (Colored Graph 3). For the (94,705) it found a 7 coloring (Colored Graph 4). And for the (163,2215) it found a 10 coloring, (Colored Graph 5). I'm with much bigger graphs, and a larger color number, a graph can be colored in *O*(*n^2^*). However, I am running out of colors that are different enough to be easily distinguishable. 

#### Steps

1. Let v be the vertex of maximal degree and color it x. 
   
   1. Let C denote the set of all vertices adjacent to at least one  colored vertex and let U denote the set of all vertices adjacent to only uncolored vertices.

2. Find a vertex in set U with maximal degree to vertices in set C. Ties are broken by selecting the vertex with minimal degree in set U. Color the vertex with x as well.

3. Repeat step 2 until U is empty. 

4. Once set U is empty, repeat from step 1 on the uncolored subgraph. On every new subgraph, change x to a new color. 

5. Stop once all vertices are colored.

##### Illustrated Example

###### Loop 1

On this first loop, vertices will be colored Red. There is a three way tie between vertices B, F, and E. A three sided coin will be flipped and B will be picked.

![RLF Example 1](./report_images/RLF1.png)

Now that B has been colored Red, we can make our sets. A, F and E are all adjacent to a colored vertex, so they will make up set C. Vertices C and D are not adjacent to any colored vertex, so they will make up set U. C is adjacent to one vertex in set C while D is adjacent to two vertices is set U. D will be the next vertex colored Red.

![RLF Example 2](./report_images/RLF2.png)

With D colored Red, vertex C joins set C. Set U is now empty. This loop stop and we continue with the uncolored subgraph.

![RLF Example 3](./report_images/RLF3.png)

###### Loop 2

In Loop 2, vertices will colored Blue. E has the highest degree and will be colored first.

![RLF Example 4](./report_images/RLF4.png)

With E colored, vertices C and F will go into set C and vertex A will go into set U. This is a somewhat trivial case as A is the only vertex in set C. It will the next vertex colored Blue.

![RLF Example 5](./report_images/RLF5.png)

With A colored, set U is empty. This loop ends and we continue with the uncolored subgraph.

![RLF Example 6](./report_images/RLF6.png)

###### Loop 3

In this loop vertices will be colored Green. This loop is a trivial case as both vertices have no adjacencies. We will color both Green.

![RLF Example 7](./report_images/RLF7.png)

With vertices F and C colored, U is empty and all vertices are now colored. We can add all the vertices back in to complete the colored graph.

![RLF Example 8](./report_images/RLF8.png)

###### All Together

We now have a valid graph coloring obtained using RLF.

![RLF Example 9](./report_images/RLF9.png)

#### Implementation

My implementation follows step for step with no major deviations. There are two areas of note. 

1. To handle ties, the degree of every vertex in U with respect to C is calculated and held in a list. This list is then sorted in reverse, largest to smallest, using Python's built-in sorting method for collections. Any vertex with a degree smaller than the largest is disregarded. The remaining vertices are put through Python's `min()` function looking the smallest degree with respect to U.

2. At the start, every edge from the graph G is copied and held for later. As the algorithm runs, rather than coloring vertices in steps 1–3, they are placed into a set s. (This idea came from a different description of RFL I saw on Wikipedia where it was explained using maximal independent sets.) In step 4, the vertices in s are removed from G and added to a set *S*. After the algorithm has finished, all the vertices are within sets in *S* and G is empty. A for loop nested in an enumerated for loop is used to read the vertices back into G. The outer loop loops through the sets in *S* and the enumerated value is used to select a color from a list of colors. The inner loop loops through the vertices of some s in *S*. This colors all vertices in some s with the same color and gives every set s a different associated color. The edges are then added back into G to complete the rebuilding process.

#### Thoughts

The hardest part about implementing RLF was managing the two sets this algorithm used. But once I got them straight, putting the steps together wasn't too difficult.

An interesting property of RLF I found while reviewing colorings is that RLF colored the Extended Barabási-Albert graph very unevenly compared to DSATUR. The vertices are not evenly distributed between different colors and most of the vertices are in colors later in the list. 

I'm not quite sure what could be causing this. My only guess comes from the fact that the Extended Barabási-Albert has about a third of its vertices close to maximal degree and the rest are of lower degree. Early in the algorithm there are a lot of adjacent vertices, so the sets are small. But later on, there are less big degrees and thus less adjacencies. So, set become bigger and there are more vertices are the same color.

#### Colored Graphs

Graph 1: (40, 140) 7-regular, 4 colors![RLF 7 regular 40 vertices](./graphs/pngs/RFL7r40v.graphml.png)

Graph 2: (300, 2215), model used: Extended Barabási-Albert, 9 colors       ![RLF extended Barabasi-Albert](./graphs/pngs/RFLeba300n5m25p25q.graphml.png)

Graph 3: (10,20), random connected graph![RLF (10,20) random dense](./graphs/pngs/RFL10p20qD.graphml.png)

Graph 4: (94,705), random connected dense graph
![RLF (94,705) random dense](./graphs/pngs/RFL94p705qD.graphml.png)

Graph 5: (163,2215), random connected dense graph
![RLF (163,2215) random dense](./graphs/pngs/RFL163p2215qD.graphml.png)

### DSATUR

DSATUR was created by Daniel Brélaz in 1979. DSATUR is called as such because is used the degree of saturation to decided which vertex to color next. A vertex's degree of saturation, or saturation degree, is the number of unique color's adjacent to that vertex.

In this example, vertex A has a saturation degree of 3. It is adjacent to three unique colors.  

![DSAT example](./report_images/DSAT_example.png)

Brélaz found the time complexity of DSATUR to be *O*(*n^2^*).

#### Steps

1. Color the vertex of maximal degree with the first color.

2. Choose the vertex of maximal degree of saturation. Break ties by choosing the vertex of maximal degree in the uncolored subgraph.

3. Color the chosen vertex with the smallest possible color (earliest in list).

4. If the graph is colored, stop. Otherwise, return to step 2.

##### Illustrated Example

Here is the graph I will be coloring. The color list will be [Red, Blue, Green, Yellow].

![DSATUR1](./report_images/DSATUR1.png)

Frist we color the vertex of maximal degree. There is a three way tie between B, F, and E. I will choose B and color it Red.

![DSATUR2](./report_images/DSATUR2.png)

Next, we select the vertex of maximal saturation degree. Vertices A, C, F, and E all have a saturation degree of 1. However, vertices F and E both have a degree of two in the uncolored subgraph while A and C only have one. This breaks half of the tie. I will flip a coin and choose vertex F. F can not be Red, so I will color it Blue.

![DSATUR3](./report_images/DSATUR3.png)

After F is colored, A and E both have a saturation degree of two.     However, E once again has the greater degree in the uncolored subgraph. So, E is chosen. E can not be Red or Blue, so it is colored Green.

![DSATUR4](./report_images/DSATUR4.png)

Now A has the highest saturation degree at 3. There are no contests, so A is chosen. It is adjacent to Red, Blue, and Green and therefore must be given the last color on the list: Yellow. Notice how vertices A, B, F, and E for a K~4~. DSATUR has colored the largest clique in this graph first.

![DSATUR5](./report_images/DSATUR5.png)

C has the next highest degree of saturation with two. The next available color it can be given is Blue.

![DSATUR6](./report_images/DSATUR6.png)

Final, with one vertices left this is a trivial case. D can be colored Red and is colored such. This graph is now has a valid coloring that was found following DSATUR.

![DSATUR7](./report_images/DSATUR7.png)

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

#### Colored Graphs

Graph 1: (40, 140) 7-regular, 5 colors
![DSATUR 7-regular 40 vertices](./graphs/pngs/DSATUR7r40v.graphml.png)

Graph 2: (100, 384), model used: Barabási-Albert, 5 colors
![DSATUR (100,384), barabasi albert](./graphs/pngs/DSATURba100n,4m.graphml.png)

Graph 3: (300, 2215), model used: Extended Barabási-Albert, 9 colors
![DSATUR (300, 2215) extended barabasi albert](./graphs/pngs/DSATUReba300n5m25p25q.graphml.png)

### TABUCOL

TABUCOL was created by A. Hertz and D. de Warre in 1987. It uses the concept of a Tabu Search to color a graph. A Tabu Search is a way of searching through a solution space to approach an optimal solution by keeping track of set of moves that would cause you to back track. 

It starts with some solution *s*. From *s* you generate a set of neighboring solutions. A neighboring solution *s'* of *s* is one where one element of the solution has been changed. For example, let vertex *v* in *G* be colored red. The neighboring solution *G'* would have *v* be colored blue. If the move that brings you to that neighbor on the tabu list, the neighbor is not considered and a new one is generated. 

Once these neighboring sets have been calculated, the neighbor with the best score is chosen as the next *s* and the move *s'* -> *s* is added to the tabu list. It is important to note that neighbor is chosen whether or not the new score is better than the old score.  This stops cycles from forming and ensure some "forward" progress is made. This then repeats until either a max number of iteration is hit or a solution satisfying a set condition is found.

Specifically for TABUCOL, *s* is defined as a set of vertex partitions {*V~1~*, *V~2~*, *V~3~*, ... *V~k~*,}. Scores, *f*(*s*), are calculated by counting the number of edges whose endpoints are in the same partition, meaning they have the same color. To generate a neighbor *s'*, some vertex *v* is recolored. To explain using the partitions; if *v* was color *i* and is now color *j*, *v* is removed from *V~i~*, added to *V~j~* and all other partitions remain unchanged. The move is denoted as (*v*, *i*) in the tabu list, meaning *v* can not return to *i*. There are two ways a tabu move becomes un-tabu. 1. Every time a tabu move is added to the list, the oldest one is removed. 2. If the score of a tabu move reaches an aspiration level, *A*(*z*) = *z-1* where *z* = the current *f*(*s*), the tabu move is considered normal. The goal of the algorithm is to find some solution where f(s) = 0. 

A time complexity was not given in the original paper.

#### Steps

1. Generate a random solution *s* and an arbitrary tabu list *T* of size 7 (The paper found 7 to be the most efficient size for the tabu list). 

2. Generate a `rep` number of neighbors *s'* such that *s*->*s'* is not in *T* or *f*(*s'*) <= *A*(*f*(*s*)). If a neighbor *s'* with *f*(*s'*) < *f*(*s*) is generated, stop generation early.

3. Select the best neighbor found to become the new *s*. Update *T* with the move *s*->*s'*

4. Repeat for a set number of iterations

5. If after all iteration, if *f*(*s*) = 0 then a valid graph coloring has been found. Otherwise, no graph coloring has been found.

##### Illustrated example

For this example I will not be going through a full execution of TABUCOL. Instead I will show one iteration of generating neighbors, calculating there score, selecting a new s, and updating the tabu list.

###### Current Solution *s*

Here is the current solution *s* from which we will generate neighbors.

It's *f*(*s*) = 2. Edges (a,b) and (f,d) have both endpoints in the same partition. We will generate three neighbors from *s*. For the sake of simplicity, we will say that none of the generated neighbors originate from tabu moves.  

![TABUCOL example s](./report_images/TABUCOL_s.png)

###### Neighbor 1

Here is the first neighbor. The color of vertex A was changed to Green. Its *f*(*s*) = 1. Only edge (f,d) has endpoints in the same partition.

![TABUCOL example neighbor1](./report_images/TABUCOL_neighbor1.png)

###### Neighbor 2

Here is neighbor 2. Vertex E was recolored to Red. Its *f*(*s*) = 4. Edges (a,b), (a,e), (b,e), and (f,d) all have endpoints in matching partitions.

![TABUCOL example neighbor2](./report_images/TABUCOL_neighbor2.png)

###### Neighbor 3

Here is neighbor 3. Vertex B was recolored to Blue. Its *f*(*s*) = 2.

Edges (b,e) and (f,d) have both endpoints in the same partition

![TABUCOL example neighbor3](./report_images/TABUCOL_neighbor3.png)

###### Selecting the Best Neighbor.

Out of the three neighbors, neighbor 1 had the best *f*(*s*). So, it is selected the new s. The move (A, Red) is added to the tabu list so that A does not get recolored Red and cause the algorithm to back track.

![TABUCOL example neighbor1](./report_images/TABUCOL_neighbor1.png)

#### Implementation

As follows, I kept my implementation very close to the algorithm. However, there is one deviation. 

The paper describes the initialization of the tabu list as "arbitrary". Meaning, the tabu list contains arbitrary tabu moves. As the oldest moves get removed with each iteration, the tabu list is slowly filled with moves generated by the algorithm. However, this is not how I originally interpret the algorithm, nor how I implemented it. Instead, I initialize the tabu list as empty. Tabu moves are added to the list until it reaches some max size where upon the oldest moves are removed to make space for new moves.

I do not think this majorly impacts the algorithm for two reasons

1. An empty list is still an arbitrary list.

2. The overall function of the tabu list is maintain. Moves that would return to previous iteration are made and held as tabu until removed or they reach the aspiration level. Other all aspects of the algorithm hold.

The one situation where an arbitrary initialization is better than an empty one is if one of the arbitrary moves happens to be beneficially. Meaning, it stops the algorithm from moving to a worse solution. I am unsure of the probability.

#### Thoughts

I find this algorithm's strategy to be very strange. All the other algorithms I have encountered before this were of the form "color the graph using a methodology and as many colors as required". TABUCOL is of the form  "try to color a graph with k colors following a methodology until a coloring is found or the time runs out". 

I find using this algorithm to be infuriating. I don't if I'm simply not using it right or I implemented it wrong, but it takes forever for it to actually find a coloring. In once case, I was trying to color a 9-regular graph with 100 vertices in 11 colors. I had TABUCOL set up to generate 100 neighbors and run for 300 iterations. If an execution didn't find a coloring, I ran a new execution on the same graph. It went for 1007 execution before I stopped it. Each execution generated 300,000 graphs. In total, 302,100,000 graphs were generated and *not a single one was a valid coloring of a 9-regular, 100 vertices graph in 11 colors.* 

I did find a somewhat silly limitation. Because the algorithm runs until it finds the specified number of none tabu neighbors, that does means there is a situation where not enough non-tabu neighbors can get generated and the algorithm is stuck. This is only possible if *v*·(*k*-1) - |*T*| < wanted number of neighbors. With the |*T*| set at 7, this limitation is really only an issue for small graphs that you might as well just color manually. 

#### Colored Graphs

These are the only two graphs I was able to color using TABUCOL.

Graph 1: (10,15) 3-regular, 3 colors 
![TABUCOL 3-regular](./graphs/pngs/tabutest1.graphml.png)

Graph 2: (10,20), 4 colors
![TABUCOL (10,20)](./graphs/pngs/tabutest2.graphml.png)

## Ant Colony Optimization

In my research, I came across published conference proceedings from an Algerian team where they proposed two new Ant Colony Optimization strategies to graph coloring. In this section I will describe Ant Colony Optimization and the two strategies laid out in the proceedings.

### Definition and Basic Structure of ACO

Ant Colony Optimization (ACO) is a metaheuristic technique that uses the foraging behavior of ants to solve problems. Simulated ants move through a graph and do some kind of work. As they move, they leave pheromones on the paths they take. These pheromones influence the behavior of subsequent ants. Ants are more likely to follow a path with higher pheromone values. Other multiple passes, the ants converge on an optimal solution. 

ACO algorithms also contain two other steps: Pheromone Decay and Daemon actions. Pheromone Decay is the action of lowering pheromone values by a set amount. This is done to slow down convergence and promote the creation of new paths. Daemon actions are adding pheromones or otherwise favoring a specific path. In most cases, this favored path is a good solution based on some heuristic information.

This leaves the pseudocode for a generalized ACO algorithm as such:

    START ACO
        RUN create_solutions_with_ants()
        RUN pheromone_decay()
        RUN daemon_actions()
    END ACO

### Strategies Similarities

Both strategies use the same equations for pheromone decay, daemon actions, and for choosing which vertex the ant visits next. The bulk of the complexity in these strategies lies these equations. I am still unsure how to adequately interpret them. I can read them and understand what they do. But why are optimal or efficient, I am entirely unsure. So, I will give an example of a pheromone update and an example of a transition rule, an equation that dictates how an ant chooses the next vertex to visit.

#### Pheromone Update

$$
\forall (v_{i},v_{j}) \in S_{k} : \tau (v_{i},v_{j}) = (1- \rho )* \tau (v_{i},v_{j}) + \rho * \tau_{0}
$$

For all vertex pairs, $(v_{i},v_{j})$, which form the solution path produced by ant $k$, $S_k$, the pheromone values for some edges, $\tau (v_{i},v_{j})$, are equal to the evaporation coefficient, $(1- \rho )$, times the pheromone value plus the pheromone trail persistence, $\rho$, multiped by the initial pheromone value, $\tau_{0}$. 

$\rho$ is a constant defined before execution. $\tau_{0}$ is set to 1 for all pairs of vertices with an edge and is set to 0 for all pairs of vertices without an edge. 

#### Transition Rule

$$
P_{ij}^{k} (t) = \frac{(\tau_{ij})^{\alpha}(t) \cdot (\eta_{ij})^{\beta}(t)} {\sum_{l\in N_{i}^{k}} (\tau_{il})^{\alpha}(t) \cdot (\eta_{il})^{\beta}(t)}
$$

The probability that ant $k$ will move from vertex $i$ to vertex $j$ at iteration $t$ is equal to the product of the pheromone value across vertices $i$ and $j$ to the power of some value $\alpha$ at iteration $t$ and the heuristic value of vertex $j$ to the power of some value $\beta$ at iteration t, all over the sum of the pheromone value across vertices $i$ and $l$ to the power of some value $\alpha$ at iteration $t$ and the heuristic value of vertex $l$ to the power of some value $\beta$ at iteration t where $l$ is some vertex neighboring ant. 

Values $\alpha$ and $\beta$ are constants set before execution. They determine the influence of pheromone values and heuristic values respectively.

Please not that this is not the whole equation. This equation is true is vertex $l$ has not yet been visited by ant $k$. Otherwise, the probability is false.

### Construction Strategy

A graph coloring is constructed by ants following a constructive method, either RLF or DSATUR. At each step, ants move to the vertex chosen by the transition rule and give it the next feasible color. This is repeated until each ant has constructed a solution. The daemon that adds pheromones are than added to the path of the best solution (fewest colors). This process repeats for a set number of iteration or a maximum execution time. The final best solution is the returned graph

The heuristic value used in the transition rule is dependent upon the constructive method implemented. For DSATUR, the heuristic value is the degree of saturation. For RLF, there are three proposed ways to find the heuristic value: 

1. The degree of the vertex with respect to set C

2. |U| - degree of the vertex with respect to set U

3. degree of the vertex in the uncolored set.

### Improvement Strategy

Rather than construct a coloring, ants are given a coloring of graph G and try to improve it. At each step, ants move to the next vertex of maximal conflict. If no vertices are in conflict, an arbitrary vertex is chosen. The ants then recolors this vertex with the color that gives the minimum number of conflicts. This continues for a maximum number of iterations. Once all iterations are complete, the best solution found is passed through a Tabu Search graphing color implementation. The daemon once again adds pheromones along the path of the best solution. This whole process repeats until a maximum number of iterations is hit or a maximum execution time is reached.

The heuristic information in this scenario is the number of conflicts a certain vertex has. 

### Results

The algorithms were tested on benchmark DIMAC graphs. Both strategies were found to be very effective. Notably the constructive strategy using RLF out preformed two of previously know best coloring algorithms, Scatter Search and Scatter Search Hybrid.   

## References

Malika Bessedik, Rafik Laib, Aissa Boulmerka, and Habiba Drias, "Ant Colony System for Graph Coloring Problem," in *Int. Conf. Comput. Intell. Model., Control and Automat., and Int. Conf. Intell. Agents, Wen Technol. and Internet Commerce*, 2005, doi: 10.1109/CIMCA.2005.1631360.

Frank Thomson Leighton, "A Graph Coloring Algorithm for Large Scheduling Problems," *J Res Natl Bur Stand*, vol. 84, no. 6, pp. 489-506, Nov/Dec, 1979, doi:10.6028/jres.084.024.

Notes:

no citations, just list an

examples pictures and make concrete

more notes on implementations 

go make clearer comments
