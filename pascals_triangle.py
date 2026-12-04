def pascal_rows(n):
    if n <= 0:
        return []
    triangle = [[1]]
    for i in range(1, n):
        prev_row = triangle[i - 1]
        current_row = [1]
        for j in range(1, i):
            val = prev_row[j - 1] + prev_row[j]
            current_row.append(val)
        current_row.append(1)
        triangle.append(current_row)
    return triangle

print(pascal_rows(5))
