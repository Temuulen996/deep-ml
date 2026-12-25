def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    if not a or not b or not a[0] or not b[0]:
        return -1

    rows_A, cols_A = len(a), len(a[0])
    rows_B, cols_B = len(b), len(b[0])

    if any(len(row) != cols_A for row in a) or any(len(row) != cols_B for row in b):
        return -1

    if cols_A != rows_B:
        return -1
    result = []
    B_T = list(zip(*b))

    for row_A in a:
        new_row = []
        for col_B in B_T:
            total = 0
            for A, B in zip(row_A, col_B):
                total += A * B
            new_row.append(total)
        result.append(new_row)
    # return [
    #     [sum(a * b for a, b in zip(row_A, col_B)) for col_B in B_T]
    #     for row_A in A
    # ].  ene iluu engiin bichiglel

    
    return result