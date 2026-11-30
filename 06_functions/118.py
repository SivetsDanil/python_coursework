def generate(num_rows):
    triangle = [[1]]
    for _ in range(1, num_rows):
        previous = triangle[-1]
        row = [1]
        row.extend(
            previous[index - 1] + previous[index]
            for index in range(1, len(previous))
        )
        row.append(1)
        triangle.append(row)
    return triangle


