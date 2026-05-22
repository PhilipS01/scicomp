# -*- coding: utf-8 -*-
import os
import sys
from typing import TextIO

sys.path.append(os.path.abspath(os.pardir))

import pymna
import numpy as np
import scipy
import unittest
import math

mypath = os.path.dirname(os.path.abspath(__file__))

class TestAssemble(unittest.TestCase):
    """Tests for the module assemble."""

    def test_matrix_types(self):
        f = 50.0  # Hz
        elements = []
        nodes = {'0': 0, '1': 1, '2': 2}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        self.assertIsInstance(Z, scipy.sparse.csc_matrix)
        self.assertIsInstance(r, np.ndarray)

    def test_matrix_shape(self):
        f = 50.0  # Hz
        elements = []
        nodes = {'0': 0, '1': 1, '2': 2}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        self.assertEqual((2, 2), Z.shape)
        self.assertEqual((2, 1), r.shape)

    def test_matrix_resistor(self):
        f = 50.0  # Hz
        R = 2  # Ohm
        elements = [{'type': 'R', 'description': 'resistor', 'name': 'R1', 'node1': 0, 'node2': 1, 'value': R}]
        nodes = {'0': 0, '1': 1}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        self.assertAlmostEqual(1 / R, Z)

    def test_matrix_inductor(self):
        f = 50.0  # Hz
        L = 6E-3  # H
        elements = [{'type': 'L', 'description': 'inductor', 'name': 'L1', 'node1': 0, 'node2': 1, 'value': L}]
        nodes = {'0': 0, '1': 1}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        omega: float = 2 * math.pi * f
        Z_expected: np.array = np.array([[0, -1], [1, 1j * omega * L]])
        np.testing.assert_array_almost_equal(Z_expected, scipy.sparse.csc_matrix.toarray(Z))

    def test_matrix_capacitor(self):
        f = 50.0  # Hz
        C = 5E-9  # F
        elements = [{'type': 'C', 'description': 'capacitor', 'name': 'C1', 'node1': 0, 'node2': 1, 'value': C}]
        nodes = {'0': 0, '1': 1}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        omega: float = 2 * math.pi * f
        self.assertAlmostEqual(1j * omega * C, Z)

    def test_matrix_current(self):
        f = 50.0  # Hz
        I = 3E-3  # A
        elements = [{'type': 'I', 'description': 'current source', 'name': 'I1', 'node1': 0, 'node2': 1, 'value': I}]
        nodes = {'0': 0, '1': 1}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        self.assertAlmostEqual(0, Z.nnz)

    def test_matrix_voltage(self):
        f = 50.0  # Hz
        U = 2  # V
        elements = [{'type': 'V', 'description': 'voltage source', 'name': 'U1', 'node1': 0, 'node2': 1, 'value': U}]
        nodes = {'0': 0, '1': 1}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        Z_expected: np.array = np.array([[0, -1], [1, 0]])
        np.testing.assert_array_almost_equal(Z_expected, scipy.sparse.csc_matrix.toarray(Z))

    def test_matrix_capacitor_2nodes(self):
        f = 50.0  # Hz
        C = 2  # F
        elements = [{'type': 'C', 'description': 'capacitor', 'name': 'C1', 'node1': 1, 'node2': 2, 'value': C}]
        nodes = {'0': 0, '1': 1, '2': 2}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        omega: float = 2 * math.pi * f
        Z_expected: np.array = 1j * omega * C * np.array([[1, -1], [-1, 1]])
        np.testing.assert_array_almost_equal(Z_expected, scipy.sparse.csc_matrix.toarray(Z))

    def test_matrix_twoinductors(self):
        f = 50.0  # Hz
        L1 = 4E-6  # H
        L2 = 2E-6  # H
        elements = [{'type': 'L', 'description': 'inductor', 'name': 'L1', 'node1': 0, 'node2': 1, 'value': L1},
                    {'type': 'L', 'description': 'inductor', 'name': 'L2', 'node1': 1, 'node2': 2, 'value': L2}]
        nodes = {'0': 0, '1': 1, '2': 2}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        omega: float = 2 * math.pi * f
        Z_expected: np.array = np.array(
            [[0, 0, -1, 1], [0, 0, 0, -1], [1, 0, 1j * omega * L1, 0], [-1, 1, 0, 1j * omega * L2]])
        np.testing.assert_array_almost_equal(Z_expected,scipy.sparse.csc_matrix.toarray(Z))

    def test_matrix_tworesistors(self):
        f = 50.0  # Hz
        R1 = 3  # Ohm
        R2 = 1.5  # Ohm
        elements = [{'type': 'R', 'description': 'resistor', 'name': 'R1', 'node1': 0, 'node2': 1, 'value': R1},
                    {'type': 'R', 'description': 'resistor', 'name': 'R2', 'node1': 1, 'node2': 2, 'value': R2}]
        nodes = {'0': 0, '1': 1, '2': 2}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        Z_expected: np.array = np.array([[1 / R1 + 1 / R2, -1 / R2], [-1 / R2, 1 / R2]])
        np.testing.assert_array_almost_equal(Z_expected, scipy.sparse.csc_matrix.toarray(Z))

    def test_matrix_RLC(self):
        f = 50.0  # Hz
        R = 2  # Ohm
        L = 6E-3  # H
        C = 5E-9  # F
        elements = [{'type': 'R', 'description': 'resistor', 'name': 'R1', 'node1': 0, 'node2': 1, 'value': R},
                    {'type': 'L', 'description': 'inductor', 'name': 'L1', 'node1': 1, 'node2': 2, 'value': L},
                    {'type': 'C', 'description': 'capacitor', 'name': 'C1', 'node1': 2, 'node2': 3, 'value': C}]
        nodes = {'0': 0, '1': 1, '2': 2, '3': 3}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        omega: float = 2 * math.pi * f
        Z_expected: np.array = np.array(
            [[1 / R, 0, 0, 1], [0, 1j * omega * C, 1j * omega * -C, -1], [0, 1j * omega * -C, 1j * omega * C, 0],
             [-1, 1, 0, 1j * omega * L]])
        np.testing.assert_array_almost_equal(Z_expected, scipy.sparse.csc_matrix.toarray(Z))

    def test_r_vector(self):
        f = 50.0  # Hz
        I = 2e-3  # A
        U = 4  # V
        elements = [{'type': 'I', 'description': 'current source', 'name': 'I1', 'node1': 0, 'node2': 1, 'value': I},
                    {'type': 'V', 'description': 'voltage source', 'name': 'U1', 'node1': 1, 'node2': 2, 'value': U}]
        nodes = {'0': 0, '1': 1, '2': 2}
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        r_expected: np.array = np.array([[I], [0], [-U]])
        np.testing.assert_array_almost_equal(r_expected, r)

    def test_maxwell_wien_bruecke_size(self):
        f = 50.0  # Hz
        try:
            filename: str = mypath + '/netlists/maxwell-wien.net'
            myfile: TextIO = open(filename)
        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        self.assertEqual((7, 7), Z.shape, msg="The system matrix for the Maxwell-Wien circuit has not the right shape")
        self.assertEqual((7, 1), r.shape, msg="The rhs for the Maxwell-Wien circuit has not the right shape")

    def test_maxwell_wien_bruecke_nnz(self):
        f = 50.0  # Hz
        try:
            filename: str = mypath + '/netlists/maxwell-wien.net'
            myfile: TextIO = open(filename)
        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        self.assertAlmostEqual(19, Z.nnz, msg="The system matrix for the Maxwell-Wien circuit has not the expected number of non-zeros")

    def test_maxwell_wien_bruecke_norm(self):
        f = 50.0  # Hz
        try:
            filename: str = mypath + '/netlists/maxwell-wien.net'
            myfile: TextIO = open(filename)
        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        [Z, r] = pymna.assemble_mna(elements, nodes, f)
        norm_expected = 3.4960294939005054
        self.assertAlmostEqual(norm_expected, scipy.sparse.linalg.norm(Z), msg="The norm of the system matrix for the Maxwell-Wien circuit is not as expected")
        self.assertAlmostEqual(10, scipy.linalg.norm(r), msg="The norm of the rhs for the Maxwell-Wien circuit is not as expected")


if __name__ == '__main__':
    unittest.main()
