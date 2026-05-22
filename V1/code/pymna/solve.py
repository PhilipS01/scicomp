# -*- coding: utf-8 -*-

import numpy as np
import time
import matplotlib.pyplot as plt
import scipy
from scipy.sparse import csc_matrix
from scipy.sparse import linalg as spla
pivot = False

def solve_system_nopivot(Z: csc_matrix, r: np.array) -> np.array:
    """
    Gaussian elimination with no pivoting.
    """
    
    # convert Z to a dense matrix A, this is bad 
    # if the size of the matrix becomes large 
    A = Z.toarray().astype(complex)
    b = r.astype(complex).reshape((r.size, 1))
    n = len(A)

    if b.shape[0] != n or b.shape[1] != 1:
        # b is not a vector of the correct size
        raise ValueError("Invalid argument: incompatible sizes between A & b.", b.size, n)
    for pivot_row in range(n-1):
        for row in range(pivot_row+1, n):
            if A[pivot_row][pivot_row] == 0:
                raise RuntimeError("Division by zero")
            multiplier = complex(A[row][pivot_row]/ A[pivot_row][pivot_row])
            #the only one in this column since the rest are zero
            A[row][pivot_row] = multiplier
            for col in range(pivot_row + 1, n):
                A[row][col] = A[row][col] - multiplier*A[pivot_row][col]
            #Equation solution column
            b[row] = b[row] - multiplier*b[pivot_row]
    x = np.zeros((n,1),dtype=complex)
    k = n-1
    x[k] = b[k]/A[k,k]
    while k >= 0:
        x[k] = (b[k] - np.dot(A[k,k+1:],x[k+1:]))/A[k,k]
        k = k-1
    return x

    ############## Aufgabe 1.2c #############
def solve_system_pivot(Z: csc_matrix, r: np.array) -> np.array:
    """
    Gaussian elimination with pivoting.
    """

    # convert Z to a dense matrix A, this is bad 
    # if the size of the matrix becomes large 
    A = Z.toarray().astype(complex)
    b = r.astype(complex).reshape((r.size, 1))
    n = len(A)

    if b.shape[0] != n or b.shape[1] != 1:
        # b is not a vector of the correct size
        raise ValueError("Invalid argument: incompatible sizes between A & b.", b.size, n)

    for pivot_row in range(n-1):
        # get largest pivot element row
        max_pivot = A[pivot_row][pivot_row]
        max_pivot_row = pivot_row
        for row in range(pivot_row+1, n):
            if abs(A[row][pivot_row]) > abs(max_pivot):
               max_pivot = A[row][pivot_row]
               max_pivot_row = row

        if max_pivot == 0:
            raise RuntimeError("Division by zero")

        # swap rows
        A_row_temp = A[pivot_row].copy()
        A[pivot_row] = A[max_pivot_row]
        A[max_pivot_row] = A_row_temp

        b_row_temp = b[pivot_row].copy()
        b[pivot_row] = b[max_pivot_row]
        b[max_pivot_row] = b_row_temp

        # elim
        for row in range(pivot_row+1, n):
            multiplier = complex(A[row][pivot_row] / A[pivot_row][pivot_row])

            A[row][pivot_row] = multiplier
            for col in range(pivot_row + 1, n):
                A[row][col] = A[row][col] - multiplier*A[pivot_row][col]

            b[row] = b[row] - multiplier*b[pivot_row]

    x = np.zeros((n,1),dtype=complex)
    k = n-1
    x[k] = b[k]/A[k,k]
    while k >= 0:
        x[k] = (b[k] - np.dot(A[k,k+1:],x[k+1:]))/A[k,k]
        k = k-1
    return x


    ############## Aufgabe 1.2a #############
def solve_system_vectorized(Z: csc_matrix, r: np.array) -> np.array:
    """
    Gaussian elimination vectorized with pivoting.
    """
    
    # convert Z to a dense matrix A, this is bad 
    # if the size of the matrix becomes large 
    A = Z.toarray().astype(complex)
    b = r.astype(complex).reshape((r.size, 1))
    n = len(A)
    
    for pivot_row in range(n-1):
        multipliers = A[pivot_row+1:, pivot_row] / A[pivot_row, pivot_row]
        A[pivot_row+1:, pivot_row] = multipliers
        A[pivot_row+1:, pivot_row+1:] -= multipliers[:, None] * A[pivot_row, pivot_row+1:]
        b[pivot_row+1:] -= multipliers[:, None] * b[pivot_row]

    x = np.zeros((n,1),dtype=complex)
    k = n-1
    x[k] = b[k]/A[k,k]
    while k >= 0:
        x[k] = (b[k] - np.dot(A[k,k+1:],x[k+1:]))/A[k,k]
        k = k-1
    return x


def solve_system(Z: csc_matrix, r: np.array) -> np.array:
    """
    This functions solves a (complex-valued) linear equation
    system of the form Zx = r and returns x
    """

    # how to get L, U and permutation matrices, see here
    # https://docs.scipy.org/doc/scipy-0.14.0/reference/generated/scipy.sparse.linalg.SuperLU.html
    lu = spla.splu(Z)
    x: np.array = lu.solve(r.reshape((r.size, 1)))
    return x

def runtime_comparison():
    """"
    compares the runtime of solvers
    edit if other solvers are used/implemented.
    """
    n = [50, 100, 200, 500]
    numberOfSolvers = 4
    for i in range(1, len(n)):
        matrix = np.ones((3, n[i]))
        matrix[2][:] = matrix[2][:] * -2
        Z = scipy.sparse.spdiags(matrix, (10, 0, -10), n[i], n[i], format="csc")
        r = np.random.rand(n[i], 1)
        runtime = np.zeros((numberOfSolvers+1,len(n)), dtype=float)
        #solve_system
        start = time.process_time_ns()
        solve_system(Z, r)
        end = time.process_time_ns()
        runtime[1][i] = end-start
        #solve_system_vectorized
        start = time.process_time_ns()
        solve_system_vectorized(Z, r)
        end = time.process_time_ns()
        runtime[2][i] = end - start
        #solve_system_pivot
        start = time.process_time_ns()
        solve_system_pivot(Z, r)
        end = time.process_time_ns()
        runtime[3][i] = end - start
        #solve_system_nopivot
        start = time.process_time_ns()
        solve_system_nopivot(Z, r)
        end = time.process_time_ns()
        runtime[4][i] = end - start

    plt.semilogx(n, runtime[1], label="LU")
    plt.semilogx(n, runtime[2], label="vectorized")
    plt.semilogx(n, runtime[3], label="pivot")
    plt.semilogx(n, runtime[4], label="nopivot")
    plt.xlabel("Dimension of matrix")
    plt.ylabel("Runtime in [ns]")
    plt.legend()
    plt.title("Runtime comparison of solving LES")
    plt.show()
    return

