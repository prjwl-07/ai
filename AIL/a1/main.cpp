#include <iostream>
#include <queue>
#include <vector>

using namespace std;

const int N = 8; // Total number of nodes (cities) in the map
char name[N] = {'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'}; // Node labels

// Straight-line (heuristic) distance from each node to Goal H (index 7)
// Used ONLY by Informed Search (A*) to estimate remaining distance
int h[N] = {10, 8, 6, 4, 12, 3, 2, 0};

// Adjacency matrix storing road distances (edge costs) between nodes
// A value of 0 means there is no direct road between those two nodes
int graph[N][N] = {
    //A  B  C  D  E  F  G  H
    { 0, 2, 0, 0, 5, 0, 0, 0}, // A (Start = 0)
    { 0, 0, 3, 4, 0, 0, 0, 0}, // B
    { 0, 0, 0, 2, 0, 5, 0, 0}, // C
    { 0, 0, 0, 0, 0, 0, 3, 6}, // D
    { 0, 0, 0, 0, 0, 4, 0, 0}, // E
    { 0, 0, 0, 0, 0, 0, 0, 3}, // F
    { 0, 0, 0, 0, 0, 0, 0, 2}, // G
    { 0, 0, 0, 0, 0, 0, 0, 0}  // H (Goal = 7)
};

// Helper function to trace and print the shortest path from Start to Goal
void printPath(int parent[], int goal) {
    vector<char> path;
    // Backtrack from goal to start using the parent array
    for (int v = goal; v != -1; v = parent[v]) {
        path.push_back(name[v]);
    }
    // Print in reverse order (Start -> ... -> Goal)
    for (int i = path.size() - 1; i >= 0; i--) {
        cout << path[i] << (i > 0 ? " -> " : "");
    }
}

// 1. UNINFORMED SEARCH: Uniform Cost Search (UCS)
// Explores nodes strictly based on actual distance traveled from start: f(n) = g(n)
void ucs(int start, int goal) {
    // Min-heap priority queue: always picks the node with the smallest cost first
    // Stores pairs as {cost, node_index}
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    
    int dist[N];      // Stores shortest known distance from start to each node
    int parent[N];    // Stores previous node in the optimal path (for backtracking)
    int visited = 0;  // Counts how many nodes were expanded (for performance analysis)

    // Initialize all distances to infinity (999) and parents to -1 (none)
    for (int i = 0; i < N; i++) {
        dist[i] = 999;
        parent[i] = -1;
    }

    // Distance to start node is 0
    dist[start] = 0;
    pq.push({0, start});

    while (!pq.empty()) {
        int u = pq.top().second; // Current node with lowest road cost
        int d = pq.top().first;  // Its cost from start
        pq.pop();

        // Skip if we already found a shorter way to 'u' earlier
        if (d > dist[u]) continue;

        visited++; // Count this node as explored
        if (u == goal) break; // Stop immediately once the goal is reached

        // Check all neighbors 'v' of current node 'u'
        for (int v = 0; v < N; v++) {
            // If road exists and going through 'u' gives a shorter path to 'v'
            if (graph[u][v] > 0 && dist[u] + graph[u][v] < dist[v]) {
                dist[v] = dist[u] + graph[u][v]; // Update shortest distance
                parent[v] = u;                   // Record 'u' as parent of 'v'
                pq.push({dist[v], v});           // Push updated cost to priority queue
            }
        }
    }

    // Display UCS results
    cout << "UNINFORMED (UCS):\nPath: ";
    printPath(parent, goal);
    cout << "\nCost: " << dist[goal] << " | Nodes Visited: " << visited << "\n\n";
}

// 2. INFORMED SEARCH: A* Search
// Uses actual distance + straight-line heuristic to guide search: f(n) = g(n) + h(n)
void astar(int start, int goal) {
    // Min-heap priority queue: picks node with lowest estimated total cost f(n)
    // Stores pairs as {f_cost, node_index}
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    
    int dist[N];      // Actual distance g(n) from start to each node
    int parent[N];    // Stores previous node in the optimal path
    int visited = 0;  // Counts nodes expanded

    // Initialize distances to infinity (999) and parents to -1
    for (int i = 0; i < N; i++) {
        dist[i] = 999;
        parent[i] = -1;
    }

    // Start node has g(start) = 0, so f(start) = 0 + h[start]
    dist[start] = 0;
    pq.push({h[start], start});

    while (!pq.empty()) {
        int u = pq.top().second; // Node with lowest f(n) = g(n) + h(n)
        pq.pop();

        visited++; // Count this node as explored
        if (u == goal) break; // Stop once goal is reached

        // Check all neighbors 'v' of current node 'u'
        for (int v = 0; v < N; v++) {
            // If road exists and going through 'u' gives a shorter actual distance g(v)
            if (graph[u][v] > 0 && dist[u] + graph[u][v] < dist[v]) {
                dist[v] = dist[u] + graph[u][v]; // Update g(v)
                parent[v] = u;                   // Record parent
                int f = dist[v] + h[v];          // Calculate f(n) = g(n) + h(n)
                pq.push({f, v});                 // Push total estimated cost to queue
            }
        }
    }

    // Display A* results
    cout << "INFORMED (A*):\nPath: ";
    printPath(parent, goal);
    cout << "\nCost: " << dist[goal] << " | Nodes Visited: " << visited << "\n";
}

int main() {
    ucs(0, 7);   // Run Uninformed Search from A (0) to H (7)
    astar(0, 7); // Run Informed Search from A (0) to H (7)
    return 0;
}