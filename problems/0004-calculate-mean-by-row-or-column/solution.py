def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    if not matrix[0] or not matrix:
        return []
    num_rows = len(matrix)
    num_cols = len(matrix[0])
    if any(len(row) != num_cols for row in matrix):
        return []
    
    if mode == "row":
        return [sum(row) / len(row) for row in matrix]
    if mode =="column":
        means = []
        for col_idx in range(num_cols):
            sum_col = 0
            for row in matrix:
                sum_col += row[col_idx]
            means.append(sum_col / num_rows)    
        return means   

        # return [sum(col) / len(col) for col in zip(*matrix)]
        # ingej hiij bolno
    return []