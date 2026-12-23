def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    if not matrix or not matrix[0]:
        return []
    return [[element * scalar for element in row] for row in matrix]
    pass