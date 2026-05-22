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

class TestParser(unittest.TestCase):
    """Tests for the module parser."""

    def test_return_types(self):
        try:
            filename: str = mypath + '/netlists/resistor.net'
            myfile: TextIO = open(filename)
        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        self.assertIsInstance(elements, list)
        self.assertIsInstance(nodes, dict)
        nodes.clear()

    def test_return_size1(self):
        try:
            filename: str = mypath + '/netlists/maxwell-wien.net'
            myfile: TextIO = open(filename)
        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        self.assertAlmostEqual(len(elements), 8)
        self.assertAlmostEqual(len(nodes), 5)
        nodes.clear()

    def test_return_size2(self):
        try:
            filename: str = mypath + '/netlists/rlciv.net'
            myfile: TextIO = open(filename)

        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        self.assertAlmostEqual(len(elements), 5)
        self.assertAlmostEqual(len(nodes), 5)
        nodes.clear()

    def test_return_numberofresistors(self):
        try:
            filename: str = mypath + '/netlists/maxwell-wien.net'
            myfile: TextIO = open(filename)

        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        cmp = list(filter(lambda element: element['type'] == 'R', elements))
        self.assertAlmostEqual(len(cmp), 4)
        nodes.clear()


    def test_return_numberofcapacitors(self):
        try:
            filename: str = mypath + '/netlists/rlciv.net'
            myfile: TextIO = open(filename)

        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        cmp = list(filter(lambda element: element['type'] == 'C', elements))
        self.assertAlmostEqual(len(cmp), 1)
        nodes.clear()

    def test_return_numberofinductors(self):
        try:
            filename: str = mypath + '/netlists/maxwell-wien.net'
            myfile: TextIO = open(filename)

        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        cmp = list(filter(lambda element: element['type'] == 'L', elements))
        self.assertAlmostEqual(len(cmp), 1)
        nodes.clear()

    def test_return_numberofvoltages(self):
        try:
            filename: str = mypath + '/netlists/maxwell-wien.net'
            myfile: TextIO = open(filename)

        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        cmp = list(filter(lambda element: element['type'] == 'V', elements))
        self.assertAlmostEqual(len(cmp), 2)
        nodes.clear()

    def test_return_numberofcurrents(self):
        try:
            filename: str = mypath + '/netlists/rlciv.net'
            myfile: TextIO = open(filename)

        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        cmp = list(filter(lambda element: element['type'] == 'I', elements))
        self.assertAlmostEqual(len(cmp), 1)
        nodes.clear()

    def test_return_nodes(self):
        try:
            filename: str = mypath + '/netlists/maxwell-wien.net'
            myfile: TextIO = open(filename)

        except:
            print("Cannot open netlist file.")
            exit(1)

        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        nodes_expected: dict = {'N001':0,'N004':1, 'N002':2, '0':3, 'N003':4}
        self.assertDictEqual(nodes_expected, nodes)
        nodes.clear()
        nodes_expected.clear()

    def test_node_notation(self):
        try:
            filename: str = mypath + '/netlists/nodesnotation.net'
            myfile: TextIO = open(filename)

        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        nodes_expected: dict = {'N_01':0, '0':1,  'P001': 2, 'N_02': 3}
        self.assertDictEqual(nodes_expected, nodes)
        nodes.clear()
        nodes_expected.clear()

    def test_maxwellwien_content(self):
        try:
            filename: str = mypath + '/netlists/maxwell-wien.net'
            myfile: TextIO = open(filename)

        except:
            print("Cannot open netlist file.")
            exit(1)
        [elements, nodes] = pymna.parse_netlist(myfile)
        myfile.close()
        nodes_expected: dict = {'N001':0, 'N004': 1, 'N002': 2, '0': 3, 'N003': 4}
        self.assertDictEqual(nodes_expected, nodes)
        nodes.clear()
        nodes_expected.clear()
        # elements check
        elements_expected = [{'type': 'V','description':'voltage source','name': 'V1','node1': 0, 'node2': 1, 'analysis': 'AC', 'value': 10.0},
        {'type': 'R','description':'resistor','name': 'R1','node1': 0, 'node2': 2, 'value': 1.5},
        {'type': 'R','description':'resistor','name': 'R2','node1': 3, 'node2': 1, 'value':2},
        {'type': 'R','description':'resistor','name': 'R3','node1': 0, 'node2': 4, 'value': 3},
        {'type': 'R','description':'resistor','name': 'R4','node1': 4, 'node2': 1, 'value': 4},
        {'type': 'L','description':'inductor','name': 'L1','node1': 2, 'node2': 3, 'value': 6e-11},
        {'type': 'C','description':'capacitor','name': 'C4','node1': 4, 'node2': 1, 'value': 1e-11},
        {'type': 'V','description':'voltage source','name': 'Vprobe','node1': 4, 'node2': 3,'analysis':'DC', 'value': 0.0}]
        self.assertListEqual(elements_expected,elements)

if __name__ == '__main__':
    unittest.main()