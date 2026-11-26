#include <iostream>
#include <vector>
#include <string>

using namespace std;

const int V = 6; // Number of states

// State names corresponding to indices 0 to 5
string states[V] = {
    "Maharashtra",    // 0
    "Gujarat",        // 1
    "Madhya Pradesh", // 2
    "Chhattisgarh",   // 3
    "Telangana",      // 4
    "Karnataka"       // 5
};

// Available colors (Domain)
string colorNames[] = {"", "Red", "Green", "Blue"};

// Adjacency Matrix representing shared borders (1 = borders touch, 0 = no border)
int graph[V][V] = {
//   MH GJ MP CG TS KA
    {0, 1, 1, 1, 1, 1}, // Maharashtra borders all 5
    {1, 0, 1, 0, 0, 0}, // Gujarat borders MH, MP
    {1, 1, 0, 1, 0, 0}, // Madhya Pradesh borders MH, GJ, CG
    {1, 0, 1, 0, 1, 0}, // Chhattisgarh borders MH, MP, TS
    {1, 0, 0, 1, 0, 1}, // Telangana borders MH, CG, KA
    {1, 0, 0, 0, 1, 0}  // Karnataka borders MH, TS
};

// Constraint Check: Verify no adjacent state has the same color
bool isSafe(int state, int c, int color[]) {
    for (int neighbor = 0; neighbor < V; neighbor++) {
        // If 'neighbor' shares a border AND already has color 'c', it's invalid
        if (graph[state][neighbor] == 1 && color[neighbor] == c) {
            return false;
        }
    }
    return true;
}

// Recursive Backtracking CSP Solver
bool solveMapColoring(int state, int m, int color[]) {
    // Base Case: All states have been assigned a valid color
    if (state == V) {
        return true;
    }

    // Try assigning colors 1 to m (Red, Green, Blue)
    for (int c = 1; c <= m; c++) {
        if (isSafe(state, c, color)) {
            color[state] = c; // Assign color

            // Recurse for the next state
            if (solveMapColoring(state + 1, m, color)) {
                return true;
            }

            // Backtrack if this color leads to a conflict later
            color[state] = 0;
        }
    }

    return false; // No valid color possible
}

int main() {
    int m = 3; // Number of colors (Red, Green, Blue)
    int color[V] = {0}; // 0 means unassigned

    cout << "--- Map Coloring (Indian States) using CSP ---\n\n";

    if (solveMapColoring(0, m, color)) {
        cout << "Valid Color Assignment Found:\n";
        for (int i = 0; i < V; i++) {
            cout << states[i] << " -> " << colorNames[color[i]] << endl;
        }
    } else {
        cout << "Solution does not exist with " << m << " colors.\n";
    }

    return 0;
}