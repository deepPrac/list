#include <iostream>
using namespace std;

// Function for Binary Search
int binarySearch(int arr[], int n, int key)
{
    int low = 0, high = n - 1;

    while (low <= high)
    {
        int mid = (low + high) / 2;

        // Element found
        if (arr[mid] == key)
            return mid;

        // Search in right half
        else if (arr[mid] < key)
            low = mid + 1;

        // Search in left half
        else
            high = mid - 1;
    }

    return -1; // Element not found
}

int main()
{
    int arr[] = {10, 20, 30, 40, 50, 60};
    int n = 6;
    int key = 40;

    int result = binarySearch(arr, n, key);

    if (result != -1)
        cout << "Element found at index: " << result;
    else
        cout << "Element not found";

    return 0;
}

// Time Complexity
// Best Case: O(1)
// Worst Case: O(log n)


// Merge sort 

#include <iostream>
using namespace std;

// Function to merge two sorted arrays
void merge(int arr[], int low, int mid, int high)
{
    int i = low;
    int j = mid + 1;
    int k = 0;

    int temp[100];

    // Compare elements and store in temp array
    while (i <= mid && j <= high)
    {
        if (arr[i] < arr[j])
            temp[k++] = arr[i++];
        else
            temp[k++] = arr[j++];
    }

    // Copy remaining elements
    while (i <= mid)
        temp[k++] = arr[i++];

    while (j <= high)
        temp[k++] = arr[j++];

    // Copy back to original array
    for (i = low, k = 0; i <= high; i++, k++)
        arr[i] = temp[k];
}

// Merge Sort function
void mergeSort(int arr[], int low, int high)
{
    if (low < high)
    {
        int mid = (low + high) / 2;

        mergeSort(arr, low, mid);
        mergeSort(arr, mid + 1, high);

        merge(arr, low, mid, high);
    }
}

int main()
{
    int arr[] = {45, 12, 78, 34, 23};
    int n = 5;

    mergeSort(arr, 0, n - 1);

    cout << "Sorted Array: ";
    for (int i = 0; i < n; i++)
        cout << arr[i] << " ";

    return 0;
}

// Time Complexity
// Best Case: O(n log n)
// Worst Case: O(n log n)