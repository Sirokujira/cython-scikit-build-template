#!/bin/bash
# Build, install and test in the current Python environment.
set -e
cd "$(dirname "$0")"
python -m pip install ".[test]"
python -m pytest tests
