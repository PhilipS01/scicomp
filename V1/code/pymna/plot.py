# -*- coding: utf-8 -*-

import math

import matplotlib.pyplot as plt
import numpy as np


def plot_solution(x: np.array, freq: float, elems: list, nodes: dict) -> None:
    """
    This function plot a solution in time domain
    """
    plt.clf()
    # collect the names of all unknowns in 'x'
    # first are the voltages in all nodes but ground
    legend: list = ['V(' + n + ')' for n in nodes.keys() if n != '0']
    # then currents through branches containing inductors 
    legend.extend(['I(' + e['name'] + ')' for e in elems if e['type'] == 'L'])
    # then currents through branches containing voltage sources 
    legend.extend(['I(' + e['name'] + ')' for e in elems if e['type'] == 'V'])

    # sample one period
    t: np.array = np.linspace(0, 1 / freq, 1000)

    # extract time domain solution 
    y: np.array = np.real(x * np.exp(2 * math.pi * 1j * freq * t))

    # plot the result
    plt.plot(t, y.T)
    plt.xlabel('Time')
    plt.ylabel('Solution')
    plt.legend(legend)
    plt.show()
