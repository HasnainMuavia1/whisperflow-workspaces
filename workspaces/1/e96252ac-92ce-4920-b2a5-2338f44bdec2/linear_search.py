"""
Linear Search implementation.
Time Complexity: O(n)
Space Complexity: O(1)
"""
from typing import List, Any

def linear_search(arr: List[Any], target: Any) -> int:
    """Return the index of *target* in *arr* using linear search.
    Returns -1 if the target is not found.
    """
    for index, element in enumerate(arr):
        if element == target:
            return index
    return -1

if __name__ == "__main__":
    data = [10, 23, 45, 70, 11]
    target = 45
    idx = linear_search(data, target)
    if idx != -1:
        print(f"Target {target} found at index {idx}")
    else:
        print("Target not found")
