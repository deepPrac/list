#include <iostream>
#include <queue>
using namespace std;

int main()
{
    int n;
    cout << "Enter number of files: ";
    cin >> n;

    priority_queue<int, vector<int>, greater<int>> pq;

    cout << "Enter file sizes:\n";
    for (int i = 0; i < n; i++)
    {
        int x;
        cin >> x;
        pq.push(x);
    }

    int cost = 0;

    // Merge smallest files first
    while (pq.size() > 1)
    {
        int a = pq.top();
        pq.pop();

        int b = pq.top();
        pq.pop();

        int sum = a + b;
        cost += sum;

        pq.push(sum);
    }

    cout << "Minimum Merge Cost = " << cost;

    return 0;
}

// Time Complexity
// O(n log n)