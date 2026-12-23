import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    init_rows = len(a)
    init_cols = len(a[0]) if init_rows > 0 else 0

    rows, cols = new_shape
    if init_cols * init_rows != rows * cols:
        return []
    
    flat = [x for row in a for x in row]
    # [1,2,3,4,5,6] (2,3)
    
    new_matrix = []
    index = 0
    for row in range(rows):
        new_row = []
        for col in range(cols):
            new_row.append(flat[index])
            index += 1
        new_matrix.append(new_row)
    return new_matrix