def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    if not matrix[0]:
        return []
    num_rows = len(matrix)
    num_cols = len(matrix[0])
    if mode == "row":
        return [sum(row) / len(row) for row in matrix]
    elif mode =="column":
        means = []
        for col_idx in range(num_cols):
            sum_col = 0
            for row in matrix:
                sum_col += row[col_idx]
            means.append(sum_col / num_rows)    
        return means    
    else:
        return []