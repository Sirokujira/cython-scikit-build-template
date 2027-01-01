# The callback may raise. `except *` on calculate() makes Cython look for
# that exception when calculate() returns, and raise it from print_pi().
# This is enough because the callback is the last thing calculate() does, on
# the same thread. C++ code that goes on calling back, or calls from another
# thread, needs a callback that catches the exception and stores it.
ctypedef void (*show_result_callback_type)(double pi) except * nogil

cdef extern from "PiCalculator.h":
    cdef cppclass PiCalculator:
        void calculate(unsigned int terms) except * nogil
        void set_show_result_callback(show_result_callback_type callback) nogil


cdef void show_result_callback(double pi) except * with gil:
    print(float(pi))


def print_pi(terms):
    cdef PiCalculator pi_calc
    pi_calc.set_show_result_callback(show_result_callback)
    cdef unsigned int terms_int = terms
    with nogil:
        pi_calc.calculate(terms_int)
