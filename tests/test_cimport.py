"""The installed package can be cimported from another Cython project."""
import os
import subprocess
import sys

import temp

SOURCE = """\
from temp.rect cimport Rectangle

def doubled_area(Rectangle rectangle):
    return 2 * rectangle.getArea()
"""


def test_cimport_from_another_project(tmp_path):
    (tmp_path / "user.pyx").write_text(SOURCE)
    result = subprocess.run(
        [sys.executable, "-m", "cython", "-3", "--cplus", "user.pyx"],
        cwd=str(tmp_path), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    assert result.returncode == 0, result.stdout.decode(errors="replace")


def test_header_named_by_the_pxd_is_installed():
    package = os.path.dirname(temp.__file__)
    assert os.path.isfile(os.path.join(package, "Rectangle.h"))
