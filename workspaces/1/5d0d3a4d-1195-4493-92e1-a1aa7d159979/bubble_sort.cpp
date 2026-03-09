#include <iostream>
#include <vector>

void bubbleSort(std::vector<int>& arr) {
    bool swapped;
    for (size_t i = 0; i < arr.size(); ++i) {
        swapped = false;
        for (size_t j = 0; j + 1 < arr.size() - i; ++j) {
            if (arr[j] > arr[j + 1]) {
                std::swap(arr[j], arr[j + 1]);
                swapped = true;
            }
        }
        if (!swapped) break; // array is sorted
    }
}

int main() {
    std::vector<int> data;
    int value;
    std::cout << "Enter integers separated by spaces (non-integer to stop): ";
    while (std::cin >> value) {
        data.push_back(value);
    }
    // Clear error state caused by non-integer input
    std::cin.clear();
    std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');

    bubbleSort(data);

    std::cout << "Sorted result:";
    for (int num : data) {
        std::cout << ' ' << num;
    }
    std::cout << std::endl;
    return 0;
}
