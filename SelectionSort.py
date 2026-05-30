# Selection Sort Assignment
# Author: Aden Osman

def selection_sort(arr):
    """
    Sorts a list in ascending order using Selection Sort.
    """

    n = len(arr)

    for i in range(n):

        # Assume first unsorted element is the smallest
        min_index = i

       # Look through the remaining list to find the lowest value
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap smallest element into correct position
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# Optional Enhancement
def selection_sort_descending(arr):
    n = len(arr)

    for i in range(n):

        max_index = i

        for j in range(i + 1, n):
            if arr[j] > arr[max_index]:
                max_index = j

        arr[i], arr[max_index] = arr[max_index], arr[i]

    return arr


print("----- Selection Sort Tests -----")

# Random Array
test1 = [64, 25, 12, 22, 11]
print("Random Array:", selection_sort(test1.copy()))

# Already Sorted
test2 = [1, 2, 3, 4, 5]
print("Already Sorted:", selection_sort(test2.copy()))

# Descending Order
test3 = [5, 4, 3, 2, 1]
print("Descending Order:", selection_sort(test3.copy()))

# All Same Values
test4 = [7, 7, 7, 7, 7]
print("All Same Values:", selection_sort(test4.copy()))

# Empty Array
test5 = []
print("Empty Array:", selection_sort(test5.copy()))

# Single Element
test6 = [10]
print("Single Element:", selection_sort(test6.copy()))

# Descending Sort Enhancement
test7 = [64, 25, 12, 22, 11]
print("Descending Sort:", selection_sort_descending(test7.copy()))
