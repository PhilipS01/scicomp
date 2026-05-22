#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 17:56:49 2020

@author: Ion Gabriel Ion, Dimitrios Loukrezis
"""

from typing import List, Tuple
import numpy as np
import scipy.sparse
import scipy.sparse.linalg
import matplotlib.pyplot as plt
import json
import pickle

from help_functions import *

plt.style.use("figure_style.mplstyle")

# propagation velocity
c = 4


##### Task 7.2 b)
def numerical_eigenfrequencies_2d(
    L_matrix: scipy.sparse.csr_matrix, propagation_speed: float, n_eigenfrequencies: int
) -> None:
    """
    Print the first n_eigenfrequencies of the L_matrix Laplace operator.
    Also return an np.array with the same eigenfrequencies
    Parameters
    ----------
    L_matrix : scipy.sparse.csr_matrix
        The discrete Laplace operator
    propagation_speed: float
        Propagation speed as a float
    n_eigenfrequencies : int
        Number of eigenfrequecies to plot.

    Returns
    -------
    np.array
        (X,) numpy array with the eigenfrequencies. X is the number of eigenfrequencies.
    np.array
        (X,V) numpy array of eigenvectors with each row corresponding to the eigenfrequency above.
    """
    # TODO:
    # Compute eigenfrequencies

    print("computed eigenfrequencies       ", None)
    raise NotImplementedError


##### Task 7.2 c)


def plot_numerical_eigenmodes(positions : np.array, triangulation: np.array, eigenmodes: np.array, eigenvalues: np.array):
    """
    Plot and save the first six eigenmodes as images.
    Save each eigenmode as "mode_i.png" with i counting from 0 to 5
    Parameters
    ----------
    positions : np.array
        (N,2) numpy array with the positions of the vertices
    triangulation : triangulation object | matplotlib.tri.Triangulation
        triangulation of the domain`
    eigenvalues : np.array
        (X,) numpy array with each row being an eigenvalue
    eigenmodes : np.array
        (X,V) numpy array with each row being an eigenmode
    
    Returns
    -------
    List[Tuple[plt.Figure,plt.Axes]]
        List of figure,axes objects
    """
    # TODO:
    # Plot eigenmodes
    # Save images
    raise NotImplementedError


##### Task 7.2 d)


def analytical_eigenfrequencies_2d(Ne, c, lx, ly):
    """
    Computes the first Ne eigenvalues using the analytical solution

    Parameters
    ----------
    Ne : integer
         number of eigenvalues.
    c : float
        propagation speed.
    lx : float
         length in x direction.
    ly : float
         length in y direction.

    Returns
    -------
    ev : numpy 1d array
         the Ne eigenvalues
    """

    raise NotImplementedError


def calculate_error(
    numerical_eigenvalues: np.array, analytical_eigenvalues: np.array
) -> np.array:
    """
    Calculate the approximation error between the numerical and the analytical eigenvalues.

    Parameters
    ----------
    numerical_eigenvalues : np.array
        (8,) numpy array of the first 8 numerical eigenfrequencies
    analytical_eigenvalues : np.array
        (8,) numpy array of the first 8 analytical eigenfrequencies

    Returns
    -------
    np.array
        (8,) absolute error between numerical and analytical eigenfrequencies.
    """

    raise NotImplementedError


# %% Convergence study

##### Task 7.2 e)


def convergence_study(grid_sizes: List[Tuple[int, int]]) -> None:
    """
    Generate and save a convergence plot of the error with finer and finer discretisation.
    Using a loglog plot, plot the error of the first eigenfrequency over the number of grid points.
    Each grid_size will get a tick mark with the label on the tick being the tuple of grid points as
    (Nx,Ny).
    Save the resulting figure as "convergence.png"

    Parameters
    ----------
    grid_sizes : List[Tuple[int,int]]
        Tuple of grid sizes to test the convergence on.

    Returns
    -------
    Tuple(Figure,Axes)
        Figure and axis objects of the convergence plot.
    """
    raise NotImplementedError


# %% Other shapes

##### Task 7.2 h)


def helmholz_L_domain() -> Tuple[np.array, np.array]:
    """
    Compute and plot the first 8 eigenmodes and eigenfrequencies of the L domain.
    Save each eigenmode as "L_mode_i.png" with i counting from 0 to 7. Set the title and
    axes label as in the previous exercises.

    Returns
    -------
    np.array
        (8,) the first 8 eigenfrequencies
    np.array
        (8,V) the first 8 eigenmodes, for each row of the corresp. eigenmode
    List[Tuple[plt.Figure,plt.Axes]]
        List of figure,axes objects for the first 8 eigenmodes
    """
    raise NotImplementedError


def main():
    # Put all your executing code here.
    # Do not call functions in the top level of the script,
    # only in the main function.
    pass


if __name__ == "__main__":
    main()
