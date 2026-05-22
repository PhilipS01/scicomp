from distutils.core import setup

setup(
    name='PyMNA',
    version='0.1.0',
    description='a Python implementation of Modified Nodal Analysis for teaching',
    author='Sebastian Schoeps',
    author_email='sebastian.schoeps@tu-darmstadt.de',
    url='https://www.cem.tu-darmstadt.de',
    packages=find_packages(exclude=('tests', 'examples'))
)

