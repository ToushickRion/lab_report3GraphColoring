# This is for my Ai Lab report-3(Graph Coloring Problem)

## 📌 Overview This project implements a **Graph Coloring algorithm** using backtracking. 
The goal is to assign colors to the vertices of a graph such that no two adjacent vertices share the same color, while using at most **K colors**. 
Graph coloring is widely used in: 
  - **Scheduling problems** (e.g., exam timetables)
  - **Register allocation** in compilers
  - **Map coloring** in geography
  - **Frequency assignment** in mobile networks

## ⚙️ How It Works 
- The graph is represented as an adjacency list.
- The algorithm tries to assign colors to each vertex one by one.
- For each vertex:
    - It checks if assigning a color is **safe** (no neighbor has the same color).
    - If safe, it assigns the color and moves to the next vertex.
    - If not, it backtracks and tries another color. 
- The program outputs whether coloring is possible with **K colors**, and if so, the color assignment.
