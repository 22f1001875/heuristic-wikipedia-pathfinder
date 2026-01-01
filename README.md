# Heuristic-Guided Wikipedia Navigation Engine

This project explores goal-directed navigation on Wikipedia by modeling
articles as nodes in a directed graph and hyperlinks as edges.

The system finds short, human-like paths between two Wikipedia pages
under a no-backtracking constraint, similar to Wikipedia racing games.

## Key Concepts
- Breadth-First Search (BFS) for shortest-path discovery
- Heuristic-guided link ordering using title similarity and hub bias
- Depth-limited search for practical performance
- Streaming path generation using Python generators
- Command-line interface for reproducible experiments

## Why Heuristics?
Plain BFS becomes impractical on Wikipedia due to the high branching
factor. Heuristics help prioritize promising links early, leading to
faster and more meaningful paths without attempting global optimality.

## Usage
```bash
python cli.py --start "Graph theory" --target "Mathematics" --depth 2

This project was built as a guided learning exercise focused on system design and graph traversal.
