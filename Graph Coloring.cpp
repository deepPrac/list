#include <iostream>

int graph[4][4] = {
    {0,1,1,1},
    {1,0,1,0},
    {1,1,0,1},
    {1,0,1,0}
};

int color[4];

// Check whether color can be assigned
bool isSafe(int node, int c)
{
    for (int i = 0; i < 4; i++)
    {
        if (graph[node][i] && color[i] == c)
            return false;
    }

    return true;
}

// Graph Coloring using backtracking
bool solve(int node, int m)
{
    // All nodes colored
    if (node == 4)
        return true;

    for (int c = 1; c <= m; c++)
    {
        if (isSafe(node, c))
        {
            color[node] = c;

            if (solve(node + 1, m))
                return true;

            // Backtrack
            color[node] = 0;
        }
    }

    return false;
}

int main()
{
    int m = 3; // Number of colors

    if (solve(0, m))
    {
        cout << "Assigned Colors:\n";

        for (int i = 0; i < 4; i++)
            cout << "Vertex " << i << " -> Color " << color[i] << endl;
    }
    else
    {
        cout << "Solution not possible";
    }

    return 0;
}

// Time Complexity - O(m^V)