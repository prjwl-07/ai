#include <iostream>
#include <vector>
#include <queue>
#include <set>
#include <cmath>
#include <algorithm>

using namespace std;

// Structure to represent a board state
struct Node {
    vector<vector<int>> board;
    int x, y;          // Coordinates of the blank tile (0)
    int g;             // Cost from start (number of moves)
    int h;             // Heuristic cost (Manhattan distance)
    vector<string> path; // Stores the sequence of moves taken

    // Overload '>' operator for the Min-Heap (Priority Queue)
    // Nodes with lowest f = g + h get highest priority
    bool operator>(const Node& other) const {
        return (g + h) > (other.g + other.h);
    }
};

// Calculate Manhattan Distance Heuristic
int calculateHeuristic(const vector<vector<int>>& current, const vector<vector<int>>& goal) {
    int h = 0;
    int N = current.size();
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            int val = current[i][j];
            if (val != 0) { // Ignore the empty space (0)
                // Find where 'val' belongs in the goal state
                for (int gi = 0; gi < N; gi++) {
                    for (int gj = 0; gj < N; gj++) {
                        if (goal[gi][gj] == val) {
                            h += abs(i - gi) + abs(j - gj);
                        }
                    }
                }
            }
        }
    }
    return h;
}

// Helper function to print the board
void printBoard(const vector<vector<int>>& board) {
    for (const auto& row : board) {
        for (int val : row) {
            if (val == 0) cout << "_ ";
            else cout << val << " ";
        }
        cout << endl;
    }
    cout << "------" << endl;
}

void solvePuzzle(vector<vector<int>> start, vector<vector<int>> goal) {
    int N = start.size();
    int startX = 0, startY = 0;

    // Locate the empty tile (0) in the initial state
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            if (start[i][j] == 0) {
                startX = i;
                startY = j;
            }
        }
    }

    // Min-heap to always explore the state with lowest f(n) = g(n) + h(n)
    priority_queue<Node, vector<Node>, greater<Node>> pq;
    
    // Set to keep track of visited board states to avoid infinite loops
    set<vector<vector<int>>> visited;

    Node root = {start, startX, startY, 0, calculateHeuristic(start, goal), {}};
    pq.push(root);
    visited.insert(start);

    // Direction arrays for moving the blank space: Up, Down, Left, Right
    int dx[] = {-1, 1, 0, 0};
    int dy[] = {0, 0, -1, 1};
    string dir[] = {"UP", "DOWN", "LEFT", "RIGHT"};

    while (!pq.empty()) {
        Node curr = pq.top();
        pq.pop();

        // Check if goal state is reached
        if (curr.board == goal) {
            cout << "Goal Reached in " << curr.g << " moves!\n\n";
            cout << "Sequence of moves: ";
            for (const string& move : curr.path) cout << move << " -> ";
            cout << "DONE\n";
            return;
        }

        // Generate all 4 possible next moves
        for (int i = 0; i < 4; i++) {
            int newX = curr.x + dx[i];
            int newY = curr.y + dy[i];

            // Check if the new position is within board boundaries
            if (newX >= 0 && newX < N && newY >= 0 && newY < N) {
                vector<vector<int>> nextBoard = curr.board;
                swap(nextBoard[curr.x][curr.y], nextBoard[newX][newY]);

                // If this board configuration hasn't been explored yet
                if (visited.find(nextBoard) == visited.end()) {
                    visited.insert(nextBoard);
                    vector<string> newPath = curr.path;
                    newPath.push_back(dir[i]);

                    int newG = curr.g + 1;
                    int newH = calculateHeuristic(nextBoard, goal);

                    pq.push({nextBoard, newX, newY, newG, newH, newPath});
                }
            }
        }
    }

    cout << "No solution exists for the given configuration.\n";
}

int main() {
    // 0 represents the vacant space
    vector<vector<int>> initial = {
        {1, 2, 3},
        {4, 0, 6},
        {7, 5, 8}
    };

    vector<vector<int>> goal = {
        {1, 2, 3},
        {4, 5, 6},
        {7, 8, 0}
    };

    cout << "Initial State:\n";
    printBoard(initial);

    cout << "Goal State:\n";
    printBoard(goal);

    solvePuzzle(initial, goal);

    return 0;
}