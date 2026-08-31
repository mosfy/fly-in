*This project has been created as part of the 42 curriculum by tfrances.*

# Fly-In Drone Simulation

## Description

Fly-In is a Python project that simulates multiple drones moving through a network of hubs and connections. Each hub can have a zone type, a color, and a capacity limit. The goal is to route drones from a start hub to an end hub while respecting the rules of the map, such as maximum occupancy per hub, connection capacity, and zone-specific costs.

The simulation reads a map file, builds the graph of hubs and links, computes a shortest path from the start to the end, and then advances the drones turn by turn while enforcing the constraints defined by the specification.

## Instructions

### Prerequisites

- Python 3.10+
- A virtual environment managed by the project tools
- The project dependencies installed with the provided Makefile

### Installation

From the project root:

```bash
make install
```

### Execution

Run the simulation with one of the map files in the `maps/` directory:

```bash
make run ARG="maps/easy/01_linear_path.txt"
```

You can replace the path with any test map, for example:

```bash
make run ARG="maps/medium/02_circular_loop.txt"
make run ARG="maps/hard/03_ultimate_challenge.txt"
```

## Algorithm and implementation strategy

### Pathfinding

The project uses Dijkstra's algorithm to compute the shortest path from the start hub to the end hub. The algorithm is implemented in `Map.dijkstra()` and `Map.shortest_path()`.

The weight of each move depends on the destination hub zone:
- `normal`: 1 turn
- `restricted`: 2 turns
- `priority`: 1 turn, but it is treated as a preferred route in the path selection logic
- `blocked`: inaccessible

### Capacity management

The simulation checks the number of drones present on each hub and also enforces a maximum connection capacity on each link. At each turn, the program evaluates the planned moves and only accepts those that respect the occupancy constraints of the destination hub and the traversal limit of the connection.

### Turn logic

The simulation is discrete-turn based. For each turn:
- drones that are not yet delivered may advance
- each move is checked against hub and connection capacity rules
- invalid or conflicting moves are skipped
- drones that reach the end hub are considered delivered
- the simulation continues until all drones have arrived

### Complexity

The pathfinding step is based on Dijkstra's algorithm and therefore behaves roughly like:
- time complexity: O((V + E) log V)
- memory complexity: O(V + E)

This is appropriate for the size of the provided maps and for a project of this scale.

### Path recalculation and caching

The implementation computes one shortest path per simulation run from the start hub to the end hub, then reuses that same path for all drones. This avoids repeated recalculation and keeps the algorithm simpler and more predictable. The path is not cached across multiple different maps or runs; it is computed once per simulation instance.

## Visual representation

This project does not currently include a graphical Pygame interface. The simulation is currently terminal-based and prints the turn-by-turn movement of drones in text form. This keeps the program lightweight and easier to run in a standard environment while still making the flow of the simulation readable.

## Resources

### References

- Dijkstra, E. W. (1959). "A note on two problems in connexion with graphs".
- Graph theory references on shortest paths and capacity-constrained routing.

### AI usage

AI tools were used to help with:
- writing docstrings
- checking lint and typing issues
- drafting documentation structure
- reviewing the correctness of the explanations published in the project files

The code itself was then validated by running the project checks and the actual execution commands.

## Example

Example configuration file:

```text
nb_drones: 2
start_hub: start 0 0 [color=green max_drones=10]
end_hub: goal 3 0 [color=red]
hub: a 1 0 [color=blue]
hub: b 2 0 [color=yellow]
connection: start-a
connection: a-b
connection: b-goal
```

Example program output:

```text
D1-a D2-a
D1-b D2-b
D1-goal D2-goal
```

This shows the simulation progressing turn by turn until all drones reach the destination.
