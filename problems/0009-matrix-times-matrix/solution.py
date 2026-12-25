def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    if not a or not a[0]:
        return -1
    if not b or not b[0]:
        return -1
    if len(a[0]) != len(b):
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

    return result