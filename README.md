# cython-scikit-build-template : Cython cmake template examples

[![pypi](https://img.shields.io/pypi/v/scikit-build-template.svg)](https://pypi.python.org/pypi/scikit-build-template)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[![Tests](https://github.com/Sirokujira/cython-scikit-build-template/actions/workflows/tests.yml/badge.svg?branch=master)](https://github.com/Sirokujira/cython-scikit-build-template/actions/workflows/tests.yml)

[![Coverage](https://coveralls.io/repos/github/Sirokujira/cython-scikit-build-template/badge.svg?branch=master)](https://coveralls.io/github/Sirokujira/cython-scikit-build-template?branch=master)
[![codecov](https://codecov.io/gh/Sirokujira/cython-scikit-build-template/branch/master/graph/badge.svg)](https://codecov.io/gh/Sirokujira/cython-scikit-build-template)

[![Maintainability](https://api.codeclimate.com/v1/badges/cbc9bab93741dc329cb7/maintainability)](https://codeclimate.com/github/Sirokujira/cython-scikit-build-template/maintainability)

[![Read the Docs](https://readthedocs.org/projects/cython-scikit-build-template/badge/?version=latest)](https://cython-scikit-build-template.readthedocs.io/en/latest/?badge=latest)


A small project to copy when you want to build Cython extension modules
with [scikit-build](https://scikit-build.readthedocs.io/) and CMake. It
builds two modules, `temp.rect` (a wrapped C++ class) and
`temp.pi_calculator` (a C++ class with a callback).

## Build and test

You need Python 3.11 or newer and a C++ compiler. pip fetches CMake,
Ninja, Cython and the rest for the build by itself.

```sh
git clone https://github.com/Sirokujira/cython-scikit-build-template
cd cython-scikit-build-template
pip install ".[test]"
pytest tests
```

```python
>>> from temp.rect import Rectangle
>>> Rectangle(1, 2, 4, 6).getArea()
12
```

Install from a clone, not by name: the `template` package on PyPI is an
unrelated project, and `scikit-build-template` there is an old version of
this one.

To build the documentation:

```sh
pip install . -r docs/requirements.txt
sphinx-build docs/source docs/build/html
```

## Files to change in your own project

| file | what it does |
|---|---|
| `pyproject.toml` | what the build needs, and the wheels a release builds |
| `setup.py` | package name, version, run-time requirements (none here) |
| `CMakeLists.txt` | finds Python, Cython and any library you wrap |
| `src/temp/CMakeLists.txt` | one block per extension module |
| `src/temp/c_rectangle.pxd` | declares the C++ class to Cython |
| `src/temp/rect.pyx`, `rect.pxd` | the Python class that wraps it |
| `src/temp/Rectangle.h`, `.cxx` | the C++ code being wrapped |

To add a module, put `<name>.pyx` in `src/temp/`, copy a block in
`src/temp/CMakeLists.txt`, and install again.

Three lines worth keeping when you copy these files:

- `# cython: binding=False` at the top of `rect.pyx`: without it
  `Rectangle.getArea(something_else)` is not refused, and crashes.
- `except +` in `c_rectangle.pxd`: a C++ exception becomes a Python one.
- `except *` in `pi_calculator.pyx`: an exception raised in a callback
  reaches the caller.

The `.pxd` files and headers are installed too, so another Cython project
can write `from temp.rect cimport Rectangle`.
[cppast2autopxd](https://github.com/Sirokujira/cppast2autopxd) can
generate the declaration `.pxd` from a C++ header;
[python-pcl_skbuild](https://github.com/Sirokujira/python-pcl_skbuild) is
a large project built this way.

## License

MIT License (see `LICENSE` file).

## jupyter notebook

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/Sirokujira/cython-scikit-build-template/master)

## Reference

# reference source github

* cython-template : https://github.com/jakevdp/cython_template

* python_cpp_example : https://github.com/benjaminjack/python_cpp_example

* effect setup.py

* scikit-build : https://scikit-build.readthedocs.io/en/latest/index.html

# build

* GitHub Actions : https://docs.github.com/actions

# Test

* pytest : https://docs.pytest.org/en/stable/customize.html

# Coverage

* coveralls : https://coveralls.io/

* codecov : https://codecov.io/

* codeclimate : https://codeclimate.com/

# doc

* readthedocs : https://readthedocs.org/

# Package

* GitHub Actions + PyPI : `.github/workflows/packaging.yml`

# generate CHANGELOG.md

* using github-changelog-generator : https://github.com/github-changelog-generatt
or/github-changelog-generator

## Replace

* LICENSE Badge : https://gist.github.com/lukas-h/2a5d00690736b4c3a7ba
 
* README.md
