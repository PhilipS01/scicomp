# -*- coding: utf-8 -*-

import math
import numpy as np
from numpy import array, block, zeros
from scipy.sparse import bmat, csc_matrix, diags


def create_blocks(elements: list, nodes: dict) -> (dict, dict):
    """
    This functions creates the main building blocks, i.e.
    incidence matrices A[e] and the diagonal matrices D[e] 
    that contain the value for e in ['R','L','C','V','I']
    """

    # Number of relevant node potentials, i.e.,
    # neglecting the ground node
    n = len(nodes) - 1

    # incidence matrices are sparse, we store
    # each matrix element by its row, column and value
    # https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html
    A: dict = dict()
    for typ in {'R', 'L', 'C', 'V', 'I'}:
        A[typ] = {'rows': [], 'cols': [], 'data': []}

    # numpy diagional matrices of capacitances, inductances, resistances
    # will be constructed from lists. Current and voltage source
    # will be converted from lists to numpy array
    D: dict = dict()
    for typ in {'R', 'L', 'C', 'V', 'I'}:
        D[typ] = []

    # Loop over all elements (R,L,C,...)
    for e in elements:
        typ: str = e['type']
        node1: int = e['node1']
        node2: int = e['node2']
        value: float = e['value']

        if typ in {'C', 'L', 'R', 'V', 'I'}:
            # store element value
            if typ == 'R':
                ############ Aufgabe 1.1a ############
                D[typ].append(1 / value) # G
                ############ Aufgabe 1.1a ############
            else:
                ############ Aufgabe 1.1a ############
                D[typ].append(value)
                ############ Aufgabe 1.1a ############

            # create a new column for the incidence
            # matrix but ignore the ground node 0
            if node1 > 0:
                ############ Aufgabe 1.1b ############
                A[typ]['rows'].append(node1 - 1)
                A[typ]['cols'].append(len(D[typ]) - 1)
                A[typ]['data'].append(1)
                ######################################
            if node2 > 0:
                ############ Aufgabe 1.1b ############
                A[typ]['rows'].append(node2 - 1)
                A[typ]['cols'].append(len(D[typ]) - 1)
                A[typ]['data'].append(-1)
                ######################################
        else:
            print('Error in element %s: unknown element type "%s"' % (e['name'], typ))
            exit(1)

    # create numpy diagonal matrices for C, L, R
    for typ in {'R', 'L', 'C'}:
        ############ Aufgabe 1.1a ############
        D[typ]: diags = diags(D[typ])
        ######################################

    # store value of voltage and current
    # sources in numpy arrays (width: 1 column)
    for typ in ['V', 'I']:
        D[typ]: array = array(D[typ]).reshape(-1, 1)

    # create sparse incidence matrices from rows, cols, data
    for typ in {'R', 'L', 'C', 'V', 'I'}:
        ############ Aufgabe 1.1b ############
        A[typ]: csc_matrix = csc_matrix((A[typ]['data'],(A[typ]['rows'], A[typ]['cols'])), shape=(n, D[typ].shape[0]))
        ######################################

    return (A, D)


def assemble_mna(elements: list, nodes: dict, f: int) -> (csc_matrix, np.array):
    """
    This functions assembles the overall MNA equation system in Laplace
    space (for frequency f) from the incidence matrices A[e] and
    diagonal matrices D[e]
    """

    [A, D] = create_blocks(elements, nodes)

    nphi: int = A['C'].shape[0]
    nL: int = A['L'].shape[1]
    nV: int = A['V'].shape[1]

    # assemble system matrices
    M: csc_matrix = bmat([
        ############ Aufgabe 1.1c ############
        [A['C'] @ D['C'] @ A['C'].T, None, None],
        [None, D['L'], None],
        [None, None, zeros((nV, nV))]
        ######################################
    ], format='csc')

    K: csc_matrix = bmat([
        [A['R'] @ D['R'] @ A['R'].T, A['L'], A['V']],
        [-A['L'].T, None, None],
        [-A['V'].T, None, None]
    ], format='csc')

    r: np.array = block([
        ############ Aufgabe 1.1c ############
        [-A['I'] @ D['I']],
        [zeros((nL, 1))],
        [-D['V']]
        ######################################
    ])

    # frequency domain
    omega: float = 2 * math.pi * f
    Z: csc_matrix = M * omega * 1j + K

    return (Z, r)
