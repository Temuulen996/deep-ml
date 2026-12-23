def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here
    # return np.array(a).T
    return [list(row) for row in zip(*a)]
    #  * operator ni spread hiih buyu [[1,2,3], [1,2,3]] -> [1,2,3], [1,2,3]

    # harin zip ni 2 list iin ijil index tei elementuudiig ijilsuulj tuple bolgodog. [1,2,3], [1,2,3] -> (1,1) , (2,2) ,(3,3)
    pass