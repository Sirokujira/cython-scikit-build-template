#! /usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import print_function
# This line replaces 'from setuptools import setup'
from skbuild import setup
from setuptools import find_packages
# from skbuild.cmaker import get_cmake_version
# from skbuild.exceptions import SKBuildError
# from packaging.version import LegacyVersion
# from distutils.version import LooseVersion
import platform

# from ctypes.util import find_library
# What the built modules import at run time: nothing. Build requirements are
# in pyproject.toml, so pip installs them only while it builds.
install_requires = []

extras_require = {
    # tests/test_cimport.py compiles a small Cython module.
    'test': ['pytest', 'Cython'],
}

MOD_NAMES = [
    'pi_calculator',
    'rect',
]

if platform.system() == 'Windows':
    # https://stackoverflow.com/questions/31262342/
    CMAKE_ARGS = ['-DCMAKE_C_COMPILER=cl.exe', '-DCMAKE_CXX_COMPILER=cl.exe']
elif platform.system() == 'Darwin':
    CMAKE_ARGS = ['-DCMAKE_C_COMPILER=clang', '-DCMAKE_CXX_COMPILER=clang++']
else:
    CMAKE_ARGS = ['-DCMAKE_C_COMPILER=gcc', '-DCMAKE_CXX_COMPILER=g++']

packages = find_packages(
    'src',
    exclude=["*.tests", "*.tests.*", "tests.*", "tests"],
)

# The pxd files, and the C++ headers they name, let other Cython projects
# `from temp.rect cimport Rectangle`. One entry per package: scikit-build
# before 1.0 ignores one for ''.
package_data = {package: ['*.pxd', '*.h'] for package in packages}

setup(
      name='scikit_build_template',
      # name='temp',
      description='cython cmake template modules',
      url='https://github.com/Sirokujira/cython-scikit-build-template',
      version='0.0.1.dev2',
      author='Tooru Oonuma',
      author_email='t753github@gmail.com',
      maintainer='Tooru Oonuma',
      maintainer_email='t753github@gmail.com',
      license='MIT',
      cmake_args=CMAKE_ARGS,
      packages=packages,
      package_data=package_data,
      zip_safe=False,
      # The extra '/' only checks that scikit-build can handle it.
      # package_dir={'scikit-build-template': 'src/'},
      package_dir={'': 'src'},
      install_requires=install_requires,
      extras_require=extras_require,
      classifiers=[
          'License :: OSI Approved :: MIT License',
          'Programming Language :: Python',
          'Programming Language :: Python :: 3',
          'Programming Language :: Python :: 3.11',
          'Programming Language :: Python :: 3.12',
          'Programming Language :: Python :: 3.13',
          'Programming Language :: Python :: 3.14',
          'Programming Language :: Python :: Implementation :: CPython',
          'Programming Language :: Python :: Implementation :: PyPy'
      ],
      )
