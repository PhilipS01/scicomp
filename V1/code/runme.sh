#!/bin/sh

if [ -x "$(command -v python3)" ]; then
	PYTHON="python3"
	PIP="pip3"
else
	PYTHON="python"
	PIP="pip"
fi

# install requirements
$PIP install -r requirements.txt

# run tests
$PYTHON -m unittest discover -s tests 

# run speed test 
$PYTHON -c 'from pymna import runtime_comparison; runtime_comparison()'

# run example
$PYTHON simulator.py examples/maxwell-wien.net
