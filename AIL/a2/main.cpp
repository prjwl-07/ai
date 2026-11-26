#include <iostream>
#include <algorithm>
using namespace std;

char board[3][3] = {
    {'1', '2', '3'},
    {'4', '5', '6'},
    {'7', '8', '9'}
};

const char AI = 'X';
const char HUMAN = 'O';

// Print the current 3x3 board
void printBoard() {
    cout << "\n";
    for (int i = 0; i < 3; i++) {
        cout << " " << board[i][0] << " | " << board[i][1] << " | " << board[i][2] << "\n";
        if (i < 2) cout << "---+---+---\n";
    }
    cout << "\n";
}

// Check if any player has won: +10 for AI, -10 for Human, 0 otherwise
int evaluate() {
    for (int i = 0; i < 3; i++) {
        // Check rows and columns
        if (board[i][0] == board[i][1] && board[i][1] == board[i][2])
            return (board[i][0] == AI) ? 10 : -10;
        if (board[0][i] == board[1][i] && board[1][i] == board[2][i])
            return (board[0][i] == AI) ? 10 : -10;
    }
    // Check diagonals
    if (board[0][0] == board[1][1] && board[1][1] == board[2][2])
        return (board[0][0] == AI) ? 10 : -10;
    if (board[0][2] == board[1][1] && board[1][1] == board[2][0])
        return (board[0][2] == AI) ? 10 : -10;

    return 0;
}

// Check if empty cells remain
bool movesLeft() {
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
            if (board[i][j] != AI && board[i][j] != HUMAN) return true;
    return false;
}

// Minimax algorithm with Alpha-Beta Pruning
int minimax(int depth, bool isMax, int alpha, int beta) {
    int score = evaluate();

    // Terminal states (subtract/add depth to prefer faster wins & slower losses)
    if (score == 10) return score - depth;
    if (score == -10) return score + depth;
    if (!movesLeft()) return 0;

    if (isMax) { // AI's turn (Maximizer)
        int best = -1000;
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                if (board[i][j] != AI && board[i][j] != HUMAN) {
                    char backup = board[i][j];
                    board[i][j] = AI; // Make move

                    best = max(best, minimax(depth + 1, false, alpha, beta));
                    alpha = max(alpha, best);

                    board[i][j] = backup; // Undo move
                    if (beta <= alpha) return best; // Alpha-Beta Pruning
                }
            }
        }
        return best;
    } else { // Human's turn (Minimizer)
        int best = 1000;
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                if (board[i][j] != AI && board[i][j] != HUMAN) {
                    char backup = board[i][j];
                    board[i][j] = HUMAN; // Make move

                    best = min(best, minimax(depth + 1, true, alpha, beta));
                    beta = min(beta, best);

                    board[i][j] = backup; // Undo move
                    if (beta <= alpha) return best; // Alpha-Beta Pruning
                }
            }
        }
        return best;
    }
}

// Find the optimal move for the AI
void findBestMove() {
    int bestVal = -1000, bestRow = -1, bestCol = -1;

    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            if (board[i][j] != AI && board[i][j] != HUMAN) {
                char backup = board[i][j];
                board[i][j] = AI;

                int moveVal = minimax(0, false, -1000, 1000);
                board[i][j] = backup;

                if (moveVal > bestVal) {
                    bestRow = i;
                    bestCol = j;
                    bestVal = moveVal;
                }
            }
        }
    }
    board[bestRow][bestCol] = AI;
}

int main() {
    cout << "Tic-Tac-Toe: You (O) vs AI (X)\n";
    printBoard();

    while (movesLeft() && evaluate() == 0) {
        // Human Turn
        int cell;
        cout << "Enter cell number (1-9): ";
        cin >> cell;
        int r = (cell - 1) / 3, c = (cell - 1) % 3;

        if (cell < 1 || cell > 9 || board[r][c] == AI || board[r][c] == HUMAN) {
            cout << "Invalid move! Try again.\n";
            continue;
        }
        board[r][c] = HUMAN;
        printBoard();
        if (evaluate() != 0 || !movesLeft()) break;

        // AI Turn
        cout << "AI is thinking...\n";
        findBestMove();
        printBoard();
    }

    int result = evaluate();
    if (result == 10) cout << "AI Wins!\n";
    else if (result == -10) cout << "You Win!\n";
    else cout << "It's a Draw!\n";

    return 0;
}