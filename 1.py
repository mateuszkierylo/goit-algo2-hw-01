def find_min_max(arr):
    if not arr:
        raise ValueError("Array must not be empty")

    def recursive_min_max(low, high):
        # Single element
        if low == high:
            return arr[low], arr[low]
        # Two elements
        if high == low + 1:
            return min(arr[low], arr[high]), max(arr[low], arr[high])
        # More than two – split and recurse
        mid = (low + high) // 2
        left_min, left_max = recursive_min_max(low, mid)
        right_min, right_max = recursive_min_max(mid + 1, high)
        # Combine results
        return min(left_min, right_min), max(left_max, right_max)

    return recursive_min_max(0, len(arr) - 1)


# === Example usage ===
data = [3, 7, 2, 9, -1, 5]
minimum, maximum = find_min_max(data)
print("Min =", minimum, "Max =", maximum)