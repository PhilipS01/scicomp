import sys
from typing import TextIO
import pymna

# try to open the netlist file given as
# command line argument
try:
    filename: str = sys.argv[1]
    myfile: TextIO = open(filename)
except:
    print("Cannot open netlist file.")
    exit(1)

# analyze the circuit in Fourier space
#  for the single frequency 'f' in Hz
f = 50

# parse the text file that contains the
# netlist in SPICE format
[elements, nodes] = pymna.parse_netlist(myfile)

# assemble the equation system in frequency
# domain, i.e. 'Z=M*j*omega+K' and 'r'
[Z, r] = pymna.assemble_mna(elements, nodes, f)

# solve the complex valued equation
# system 'Zx=r'
x = pymna.solve_system(Z, r)

# plot the solution in time domain
pymna.plot_solution(x, f, elements, nodes)

x2 = pymna.solve_system_nopivot(Z, r)
pymna.plot_solution(x2, f, elements, nodes)

x3 = pymna.solve_system_pivot(Z, r)
pymna.plot_solution(x3, f, elements, nodes)

x4 = pymna.solve_system_vectorized(Z, r)
pymna.plot_solution(x4, f, elements, nodes)
