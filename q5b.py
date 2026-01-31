import threading

# -----------------------------
# Global Arrays
# -----------------------------
unsorted_array = [34, 7, 23, 32, 5, 62, 14, 9]
n = len(unsorted_array)

mid = n // 2
left_part = unsorted_array[:mid]
right_part = unsorted_array[mid:]

merged_array = [0] * n

# -----------------------------
# Sorting Thread Function
# -----------------------------
def sort_sublist(sublist):
    sublist.sort()

# -----------------------------
# Merging Thread Function
# -----------------------------
def merge_lists():
    i = j = k = 0
    while i < len(left_part) and j < len(right_part):
        if left_part[i] <= right_part[j]:
            merged_array[k] = left_part[i]
            i += 1
        else:
            merged_array[k] = right_part[j]
            j += 1
        k += 1

    while i < len(left_part):
        merged_array[k] = left_part[i]
        i += 1
        k += 1

    while j < len(right_part):
        merged_array[k] = right_part[j]
        j += 1
        k += 1

# -----------------------------
# Thread Creation
# -----------------------------
t1 = threading.Thread(target=sort_sublist, args=(left_part,))
t2 = threading.Thread(target=sort_sublist, args=(right_part,))

t1.start()
t2.start()

t1.join()
t2.join()

t3 = threading.Thread(target=merge_lists)
t3.start()
t3.join()

# -----------------------------
# Output
# -----------------------------
print("Original Array:", unsorted_array)
print("Sorted Array:", merged_array)
