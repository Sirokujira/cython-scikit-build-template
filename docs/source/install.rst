Installation Guide
==================

You need Python 3.11 or newer and a C++ compiler (Visual Studio on
Windows, clang on macOS, g++ on Linux). pip fetches CMake, Ninja, Cython
and the rest for the build by itself.

Install from a clone::

  $ git clone https://github.com/Sirokujira/cython-scikit-build-template
  $ cd cython-scikit-build-template
  $ pip install .

Do not install it by name: the ``template`` package on PyPI is an
unrelated project, and ``scikit-build-template`` there is an old version
of this one.

Run the tests::

  $ pip install ".[test]"
  $ pytest tests

When the build fails, ``pip install -v .`` shows the whole log. Delete the
``_skbuild`` directory before trying again if the error mentions a stale
CMake cache.

Uninstall::

  $ pip uninstall scikit_build_template
