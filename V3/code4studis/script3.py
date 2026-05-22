#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 18:07:38 2020

@author: Ion Gabriel Ion, Dimitrios Loukrezis
"""

from typing import Tuple
import numpy as np
import scipy.sparse
import scipy.sparse.linalg
import matplotlib.pyplot as plt
import matplotlib
import json
import pickle
from help_functions import *

plt.style.use("figure_style.mplstyle")

# propagation velocity
c = 4
# Simulation time 
Tmax = 20


def calc_cfl_condition(
    simulation_time: float, x_step: float, y_step: float
) -> Tuple[float, np.array]:
    """
    Calculate the largest usable time step using the CFL condition
    Largest is measured in the sense that the returned array cannot be of fewer time steps without breaking
    the CFL condition.

    Parameters
    ----------
    simulation_time : float
        Duration of the simulation starting from t = 0
    x_step : float
        Step size in x direction
    y_step : float
        Step size in y direction

    Returns
    -------
    float
        largest usable time step
    np.array
        (N,) array of time steps including 0 at index 0 and simulation_time at index N

    """
    raise NotImplementedError


##### Task 7.3 3)


##### Task 7.3 d)
def compute_initial_conditions(x: np.array, y: np.array) -> np.array:
    """
    Compute the intial condition.

    Parameters
    ----------
    pos : np.array
        (N,2) array of x,y coordinates of the grid points
    conn: np.array
        (N,4) array of connectivity of the grid points
    bnd: list of int
        list of indices of the boundary points

    Returns
    -------
    np.array
        (N,) array of u(0) values
    """

    raise NotImplementedError


def animate_solution(
    positions: np.array,
    solution: np.array,
    time_steps: np.array,
    triangulation: matplotlib.tri.Triagulation,
):
    """
    Animate the solution in time. Irrelevant for the grading. For visual pleasure only.

    Parameters
    ----------
    solution : np.array
        solution matrix for shape (N,Nt), Nt the number of time steps and N the number of grid points.
    time_steps : np.array
        (Nt,) array of time steps
    triangulation : matplotlib.tri.Triagulation
        triangulation of the grid either obtained by get_triangulation() or by using matplotlib.tri.Triangulation() on the grid points and connectivity.

    """

    plt.figure()
    umin = np.min(solution)
    umax = np.max(solution)
    for i in range(len(time_steps)):
        if i % 2 == 0:
            plt.clf()
            plt.title("time " + str(time_steps[i]))

            plt.tripcolor(
                positions[:, 0],
                positions[:, 1],
                solution[:, i],
                triangles=triangulation,
                cmap="jet",
            )
            plt.clim(umin, umax)
            plt.colorbar()
            plt.pause(0.1)


##### Task 7.3 g)


def plot_frequency_response(solution: np.array, position: np.array):
    """
    Calculate frequency response of the the solution at a given position
    Plot the resulting spectrum and save the figure as "response.png"
    Parameters
    ----------
    solution : np.array
        (X,Nt) solution of the Helmholz problem with each column being one timestep
    position : np.array
        (2,) x,y coordinates for the spectrum to analyse
    """

    raise NotImplementedError


def main():
    # Put all your executing code here.
    # Do not call functions in the top level of the script,
    # only in the main function.
    pass


if __name__ == "__main__":
    main()
