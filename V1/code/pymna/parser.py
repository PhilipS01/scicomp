# -*- coding: utf-8 -*-

import re
import io
import pymna


# lookup table: node names->numbers
nodes: dict = {}

# define metric unit prefixes
units: dict = {  #
    'f': 1E-15,  # Femto
    'p': 1E-12,  # Pico
    'n': 1E-09,  # Nano
    'u': 1E-06,  # Mikro
    'µ': 1E-06,  # Mikro
    'm': 1E-03,  # Milli
    'k': 1E+03,  # Kilo
    'Meg': 1E+06,  # Mega
    'G': 1E+09,  # Giga
    'T': 1E+12  # Tera
}


def parse_b(i: int, line: str) -> dict:
    """
    This function parses a behavioral source B from a string 
    """

    # new element 
    elem: dict = {}
    # set type
    elem['type']: str = 'B'
    elem['description']: str = 'behavioral voltage or current source'
    # regexp
    mm: re.Match = re.match('^([bB])([A-Za-z0-9]*)[ ]+([A-Za-z0-9]+)[ ]+([A-Za-z0-9]+)[ ]+([IV])=(.*)', line)
    if mm:
        # get name
        elem['name']: str = mm.group(1) + mm.group(2)
        # get global number for node
        n1: str = mm.group(3)
        if not n1 in nodes:
            nodes[n1] = len(nodes)
        elem['node1']: int = nodes[n1]
        # get global number for node 2
        n2: str = mm.group(4)
        if not n2 in nodes:
            nodes[n2] = len(nodes)
        elem['node2']: int = nodes[n2]
        # get subtype
        elem['subtype']: str = mm.group(5)
        # get subtype
        elem['value']: str = mm.group(6)
    else:
        print('Error in line %d: cannot parse %s: %s' % (i, elem['description'], line))
        exit(1)
    return elem


def parse_c(i: int, line: str) -> dict:
    """
    This function parses a capacitance C from a string 
    """

    # new element 
    elem: dict = {}
    # set type
    elem['type']: str = 'C'
    elem['description']: str = 'capacitor'
    # regexp
    mm: re.Match = re.match(
        '^([cC])' + '([A-Za-z0-9_]*)' + '[ ]+([A-Za-z0-9_]+)[ ]+([A-Za-z0-9]+)[ ]+([0-9\.]+)(f|p|n|u|µ|m|k|Meg|G|T|).*',
        line)
    if mm:
        # get name
        elem['name']: str = mm.group(1) + mm.group(2)
        # get global number for node 1
        n1: str = mm.group(3)
        if not n1 in nodes:
            nodes[n1] = len(nodes)
        elem['node1']: int = nodes[n1]
        # get global number for node 2
        n2: str = mm.group(4)
        if not n2 in nodes:
            nodes[n2] = len(nodes)
        elem['node2']: int = nodes[n2]
        # get value
        value: float = float(mm.group(5))
        if mm.group(6) == '':
            scale: float = 1.0
        else:
            scale: float = units[mm.group(6)]
        elem['value']: float = value * scale
    else:
        print('Error in line %d: cannot parse %s: %s' % (i, elem['description'], line))
        exit(1)
    return elem


def parse_i(i: int, line: str) -> dict:
    """
    This function parses a current source I from a string 
    """

    # new element 
    elem: dict = {}
    # set type
    elem['type']: str = 'I'
    elem['description']: str = 'current source'
    # regexp
    mm: re.Match = re.match(
        '^([iI])' + '([A-Za-z0-9_]*)' + '[ ]+([A-Za-z0-9_]+)[ ]+([A-Za-z0-9_]+)[ ]+(AC|DC|)[ ]*([0-9\.]+)(f|p|n|u|µ|m|k|Meg|G|T|).*',
        line)
    if mm:
        # get name
        elem['name']: str = mm.group(1) + mm.group(2)
        # get global number for node 1
        n1: str = mm.group(3)
        if not n1 in nodes:
            nodes[n1] = len(nodes)
        elem['node1']: int = nodes[n1]
        # get global number for node 2
        n2: str = mm.group(4)
        if not n2 in nodes:
            nodes[n2] = len(nodes)
        elem['node2']: int = nodes[n2]
        # get analysis type
        if mm.group(5) != '':
            elem['analysis']: str = mm.group(5)
        else:
            elem['analysis']: str = 'DC'
        # get value
        value: float = float(mm.group(6))
        if mm.group(7) == '':
            scale: float = 1.0
        else:
            scale: float = units[mm.group(7)]
        elem['value']: float = value * scale
    else:
        print('Error in line %d: cannot parse %s: %s' % (i, elem['description'], line))
        exit(1)
    return elem


def parse_l(i: int, line: str) -> dict:
    """
    This function parses an inductance L from a string 
    """

    # new element 
    elem: dict = {}
    # set type
    elem['type']: str = 'L'
    elem['description']: str = 'inductor'
    # regexp
    mm: re.Match = re.match(
        '^([lL])([A-Za-z0-9_]*)' + '[ ]+([A-Za-z0-9_]+)[ ]+([A-Za-z0-9_]+)[ ]+([0-9\.]+)(f|p|n|u|µ|m|k|Meg|G|T|).*',
        line)
    if mm:
        # get name
        elem['name']: str = mm.group(1) + mm.group(2)
        # get global number for node 1
        n1: str = mm.group(3)
        if not n1 in nodes:
            nodes[n1] = len(nodes)
        elem['node1']: int = nodes[n1]
        # get global number for node 2
        n2: str = mm.group(4)
        if not n2 in nodes:
            nodes[n2] = len(nodes)
        elem['node2']: int = nodes[n2]
        # get value
        value: float = float(mm.group(5))
        if mm.group(6) == '':
            scale: float = 1.0
        else:
            scale: float = units[mm.group(6)]
        elem['value']: float = value * scale
    else:
        print('Error in line %d: cannot parse %s: %s' % (i, elem['description'], line))
        exit(1)
    return elem


def parse_r(i: int, line: str) -> dict:
    """
    This function parses a resistance R from a string 
    """

    # new element 
    elem: dict = {}
    # set type
    elem['type']: str = 'R'
    elem['description']: str = 'resistor'
    # regexp
    mm: re.Match = re.match(
        '^([rR])([A-Za-z0-9_]*)[ ]+([A-Za-z0-9_]+)[ ]+([A-Za-z0-9_]+)[ ]+([0-9\.]+)(f|p|n|u|µ|m|k|Meg|G|T|).*',
        line)
    if mm:
        # get name
        elem['name']: str = mm.group(1) + mm.group(2)
        # get global number for node 1
        n1: str = mm.group(3)
        if not n1 in nodes:
            nodes[n1] = len(nodes)
        elem['node1']: int = nodes[n1]
        # get global number for node 2
        n2: str = mm.group(4)
        if not n2 in nodes:
            nodes[n2] = len(nodes)
        elem['node2']: int = nodes[n2]
        # get value
        value: float = float(mm.group(5))
        if mm.group(6) == '':
            scale: float = 1.0
        else:
            scale: float = units[mm.group(6)]
        elem['value']: float = value * scale
    else:
        print('Error in line %d: cannot parse %s: %s' % (i, elem['description'], line))
        exit(1)
    return elem


def parse_v(i: int, line: str) -> dict:
    """
    This function parses a voltage source V from a string 
    """

    # new element 
    elem: dict = {}
    # set type
    elem['type']: str = 'V'
    elem['description']: str = 'voltage source'
    # regexp
    mm: re.Match = re.match(
        '^([vV])([A-Za-z0-9_]*)[ ]+([A-Za-z0-9_]+)[ ]+([A-Za-z0-9_]+)[ ]+(AC|DC|)[ ]*([0-9\.]+)(f|p|n|u|µ|m|k|Meg|G|T|).*',
        line)
    if mm:
        # get name
        elem['name']: str = mm.group(1) + mm.group(2)
        # get global number for node 1
        n1: str = mm.group(3)
        if not n1 in nodes:
            nodes[n1]: int = len(nodes)
        elem['node1']: int = nodes[n1]
        # get global number for node 2
        n2: str = mm.group(4)
        if not n2 in nodes:
            nodes[n2]: int = len(nodes)
        elem['node2']: int = nodes[n2]
        # get analysis type
        if mm.group(5) != '':
            elem['analysis']: str = mm.group(5)
        else:
            elem['analysis']: str = 'DC'
        # get value
        value: float = float(mm.group(6))
        if mm.group(7) == '':
            scale: float = 1.0
        else:
            scale: float = units[mm.group(7)]
        elem['value']: float = value * scale
    else:
        print('Error in line %d: cannot parse %s: %s' % (i, elem['description'], line))
        exit(1)
    return elem


def parse_netlist(netlist: io.TextIOWrapper) -> (list, dict):
    """
    This function parses the netlist given by a multiline string
    """

    # data structure read from netlist, it
    # contains all elements with incidences
    elements: list = []

    # clear nodes since this function may be called multiple times
    nodes.clear()

    for i, line in enumerate(netlist):
        # strip line breaks
        line: str = line.rstrip("\n\r")
        # get type
        if len(line) > 0:
            elemtype: str = line[0].lower()
            # start parsing
            if elemtype == '*':
                pass  # ignore comments for now
            elif elemtype == '.':
                pass  # ignore directives for now
            elif elemtype == 'b':
                elements.append(parse_b(i, line))
            elif elemtype == 'c':
                elements.append(parse_c(i, line))
            elif elemtype == 'i':
                elements.append(parse_i(i, line))
            elif elemtype == 'l':
                elements.append(parse_l(i, line))
            elif elemtype == 'r':
                elements.append(parse_r(i, line))
            elif elemtype == 'v':
                elements.append(parse_v(i, line))
            else:
                print('Error in line %d: unknown element type "%s"' % (i, elemtype))
                exit(1)

    return [elements, nodes]
