def count_paths(rows, cols):
    if rows < 1 or cols < 1:
        return 0
    if rows == 1 or cols == 1:
        return 1
    return count_paths(rows - 1, cols) + count_paths(rows, cols - 1)

print(count_paths(3, 3))  # Output: 6
print(count_paths(3, 7))  # Output: 28
