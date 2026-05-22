# -*- coding: utf-8 -*-
import os
import sys
from typing import TextIO

sys.path.append(os.path.abspath(os.pardir))

import pymna
import numpy as np
import scipy
import unittest


class TestSolve(unittest.TestCase):
    """Tests for the module solve (Gauss algorithm)."""

    def test_gauss_type(self):
        row = np.array([0, 2, 2, 0, 1, 2])
        col = np.array([0, 0, 1, 2, 1, 2])
        data = np.array([1.0, 2j, 13, 4, 5, 6])
        A = scipy.sparse.csc_matrix((data, (row, col)), shape=(3, 3))
        b = np.array([[0, 5.0, 2]]).reshape(3, 1)
        x = pymna.solve_system_nopivot(A, b)
        self.assertIsInstance(x, np.ndarray, msg="The return type of solve_system_nopivot is not correct")

    def test_nopivot_noncomplexmatrix(self):
        bool = False
        row = np.array([0, 2, 2, 0, 1, 2])
        col = np.array([0, 0, 1, 2, 1, 2])
        data = np.array([1.0, 2, 13, 4, 5, 6])
        A = scipy.sparse.csc_matrix((data, (row, col)), shape=(3, 3))
        b = np.array([[0, 5.0, 2]]).reshape(3, 1)
        try:
            x = pymna.solve_system_nopivot(A, b)
        except TypeError:
            bool = True
        self.assertFalse(bool, msg="TypeError: solve_system_nopivot cannot handle non-complex matrices A")

    def test_gauss_size(self):
        row = np.array([0, 2, 2, 0, 1, 2])
        col = np.array([0, 0, 1, 2, 1, 2])
        data = np.array([1.0, 2j, 13, 4, 5, 6])
        A = scipy.sparse.csc_matrix((data, (row, col)), shape=(3, 3))
        b = np.array([[0, 5.0, 2]]).reshape(1, 3)
        x = pymna.solve_system_nopivot(A, b)
        x_expected = pymna.solve_system(A, b)
        self.assertEqual(x_expected.shape, x.shape, msg="The return of solve_system_nopivot has not the expected shape")

    def test_gauss_values(self):
        row = np.array([0, 2, 2, 0, 1, 2])
        col = np.array([0, 0, 1, 2, 1, 2])
        data = np.array([1.0, 2j, 13, 4, 5, 6])
        A = scipy.sparse.csc_matrix((data, (row, col)), shape=(3, 3))
        b = np.array([[0, 5.0, 2]]).reshape(3, 1)
        x = pymna.solve_system_nopivot(A, b)
        x_expected = pymna.solve_system(A, b)
        np.testing.assert_array_almost_equal(x_expected, x,
                                             err_msg="The return type of solve_system_nopivot has not the expected values")

    # this test shall fail without pivoting
    @unittest.expectedFailure
    def test_gauss_nopivot(self):
        bool = False
        row = np.array([0, 0, 1, 2, 2, 2])
        col = np.array([0, 1, 2, 0, 1, 2])
        data = np.array([1.0, 3.0, 3, 1, 6, 2])
        A = scipy.sparse.csc_matrix((data, (row, col)), shape=(3, 3))
        b = np.array([[0, 5.0, 2]]).reshape(3, 1)
        try:
            x = pymna.solve_system_nopivot(A, b)
        except RuntimeError:
            bool = True
        self.assertFalse(bool, msg="solve_system_nopivot does not work for this matrix without pivoting")

    @unittest.skipIf(hasattr(pymna, "solve_system_pivot") == False, "Pivoting is not yet implemented")
    def test_gauss_pivot(self):
        row = np.array([0, 0, 1, 2, 2, 2])
        col = np.array([0, 1, 2, 0, 1, 2])
        data = np.array([1.0, 3.0, 3, 1, 6, 2])
        A = scipy.sparse.csc_matrix((data, (row, col)), shape=(3, 3))
        b = np.array([[0, 5.0, 2]]).reshape(3, 1)
        x = pymna.solve_system_pivot(A, b)
        x_expected = pymna.solve_system(A, b)
        np.testing.assert_array_almost_equal(x_expected, x,
                                             err_msg="The output of solve_system_pivot has not the expected values")

    @unittest.skipIf(hasattr(pymna, "solve_system_vectorized") == False, "Vectorized Gauss is not implemented yet")
    def test_gauss_vectorized(self):
        row = np.array([0, 2, 2, 0, 1, 2])
        col = np.array([0, 0, 1, 2, 1, 2])
        data = np.array([1.0, 2j, 13, 4, 5, 6])
        A = scipy.sparse.csc_matrix((data, (row, col)), shape=(3, 3))
        b = np.array([[0, 5.0, 2]]).reshape(3, 1)
        x = pymna.solve_system_vectorized(A, b)
        x_expected = pymna.solve_system(A, b)
        np.testing.assert_array_almost_equal(x_expected, x,
                                             err_msg="The output of solve_system_vectorized has not the expected values")


if __name__ == '__main__':
    unittest.main()
