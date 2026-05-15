#include <iostream>
using namespace std;

int max(int a, int b)
{
    return (a > b) ? a : b;
}

// Knapsack using recursion
int knapsack(int wt[], int val[], int n, int W)
{
    // Base condition
    if (n == 0 || W == 0)
        return 0;

    // If weight exceeds capacity
    if (wt[n - 1] > W)
        return knapsack(wt, val, n - 1, W);

    // Maximum of including or excluding item
    return max(
        val[n - 1] + knapsack(wt, val, n - 1, W - wt[n - 1]),
        knapsack(wt, val, n - 1, W)
    );
}

int main()
{
    int wt[] = {10, 20, 30};
    int val[] = {60, 100, 120};
    int W = 50;

    int n = 3;

    cout << "Maximum Profit = " << knapsack(wt, val, n, W);

    return 0;
}
// Time Complexity
// O(2^n)