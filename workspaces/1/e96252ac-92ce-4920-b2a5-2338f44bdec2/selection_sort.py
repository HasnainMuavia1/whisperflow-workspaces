"""
Selection Sort implementation.
Time Complexity: O(n^2)
Space Complexity: O(1) additional (in-place)
"""
from typing import List

def selection_sort(arr: List[int]) -> List[int]:
    """Return a new list containing the sorted elements of *arr* using selection sort.
    The original list is not modified.
    """
    # Work on a copy to avoid side‑effects
    result = arr.copy()
    n = len(result)
    for i in range(n - 1):
        # Assume the minimum is the first unsorted element
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        # Swap the found minimum element with the first unsorted element
        result[i], result[min_idx] = result[min_idx], result[i]
    return result

if __name__ == "__main__":
    sample = [64, 25, 12, 22, 11]
    print("Original:", sample)
    print("Sorted:", selection_sort(sample))
