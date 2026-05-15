#include <iostream>
    {
        if (board[i][j])
            return false;
    }

    // Lower diagonal
    for (int i = row, j = col; i < 8 && j >= 0; i++, j--)
    {
        if (board[i][j])
            return false;
    }

    return true;
}

// Backtracking function
bool solve(int col)
{
    // All queens placed
    if (col >= 8)
        return true;

    for (int i = 0; i < 8; i++)
    {
        if (isSafe(i, col))
        {
            board[i][col] = 1;

            if (solve(col + 1))
                return true;

            // Backtrack
            board[i][col] = 0;
        }
    }

    return false;
}

int main()
{
    if (solve(0))
    {
        cout << "Solution:\n";

        for (int i = 0; i < 8; i++)
        {
            for (int j = 0; j < 8; j++)
                cout << board[i][j] << " ";

            cout << endl;
        }
    }
    else
    {
        cout << "No solution exists";
    }

    return 0;
}

// Time Complexity
// O(8!)