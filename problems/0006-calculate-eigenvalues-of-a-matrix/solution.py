import cmath
import math
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
        return []
    a, b = matrix[0]
    c, d = matrix[1]
    
    trace = a + d
    det = a*d - b*c
    disc = trace**2 - 4 * det

    eigenvalues = []
    
    if disc >= 0:
        sqrt_disc = math.sqrt(disc)
        lam1 = (trace + sqrt_disc) / 2
        lam2 = (trace - sqrt_disc) / 2
        eigenvalues.append(lam1)
        eigenvalues.append(lam2)
    else: 
        return []
    return eigenvalues