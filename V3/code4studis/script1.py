#!/usr/bin/env python3
# --8 -*-
"""
Created on Thu Dec 17 14:42:13 2020

@author: Ion Gabriel Ion, Dimitrios Loukrezis
"""

from typing import Callable
import numpy as np
import scipy.sparse
import scipy.sparse.linalg
import matplotlib.pyplot as plt

import pathlib

style_file = next(pathlib.Path().cwd().rglob("figure_style.mplstyle"))
plt.style.use(style_file)

from help_functions import *


##### Task 7.1 a)
def plot_grid(file_name: str, border_only: bool):
    """
    Save an image of the grid_points from the grid saved in file_name.
    Plot either the full set or only the boundary if border_only is True.
    Save the figure as "plot_grid.png" if the whole grid is plotted and
    "plot_boundary.png" if only the boundary is plotted.

    Parameters
    ----------
    file_name : str
        File name to grid file
    border_only : bool
        Whether or not to display the full grid or only the boundary.

    Returns
    -------
    figure,axes objects

    """
    # read from file
    points, conn, bd = load_from_file(pathlib.Path(file_name))

    # show the grid points
    border_points = points[bd]

    mask = np.ones(len(points), dtype=bool)
    mask[bd] = False
    inner_points = points[mask]

    plt.clf()
    plt.scatter(border_points[:,0], border_points[:,1], marker='.', color='red')
    if not border_only:
        plt.scatter(inner_points[:,0], inner_points[:,1], marker='.')

    # save a file
    plt.xlabel("x")
    plt.ylabel("y")
    plt.tight_layout()
    plt.savefig("plot_boundary.png" if border_only else "plot_grid.png", )
    return plt


#####


##### Task 7.1 b)
def plot_function(file_name: str, function: Callable):
    """
    Plot and save a function on a given shape.
    Save the plot as an png image "plot_function.png".

    Parameters
    ----------
    file_name : str
        String file path to a shape.
    function : Callable
        Callable function that evaluates on f(x,y), x and y being arrays of numbers.

    Returns
    -------
    figure,axes objects

    """

    # read from file
    points, conn, bd = load_from_file(pathlib.Path(file_name))

    plt.clf()
    # plot the function on the given shape
    plt.tripcolor(points[:,0], points[:,1], function(points[:,0], points[:,1]))

    # Save the figure
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig("plot_function.png", bbox_inches='tight')
    return plt


def main():
    plot_grid("Cshape_2.txt", True)
    plot_grid("Cshape_2.txt", False)
    plot_function("Cshape_2.txt", lambda x,y: np.sin(2*np.pi*x) * np.sin(2*np.pi*y))


if __name__ == "__main__":
    main()


#####
