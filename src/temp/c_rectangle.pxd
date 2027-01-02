cdef extern from "Rectangle.h" namespace "shapes":
    cdef cppclass Rectangle:
        Rectangle(int, int, int, int)
        int x0, y0, x1, y1
        # `except +`: a C++ exception becomes a Python one (here
        # std::overflow_error -> OverflowError) instead of ending Python.
        int getLength() except +
        int getHeight() except +
        int getArea() except +
        void move(int, int) except +
