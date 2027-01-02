#include "Rectangle.h"

#include <climits>
#include <stdexcept>

using namespace shapes;

// int arithmetic wraps around without a word when the result does not fit.
static int toInt(long long value)
{
    if (value < INT_MIN || value > INT_MAX)
        throw std::overflow_error("the result does not fit a C int");
    return static_cast<int>(value);
}

Rectangle::Rectangle(int X0, int Y0, int X1, int Y1)
{
    x0 = X0;
    y0 = Y0;
    x1 = X1;
    y1 = Y1;
}

Rectangle::~Rectangle()
{
}

int Rectangle::getLength()
{
    return toInt(static_cast<long long>(x1) - x0);
}

int Rectangle::getHeight()
{
    return toInt(static_cast<long long>(y1) - y0);
}

int Rectangle::getArea()
{
    return toInt(static_cast<long long>(getLength()) * getHeight());
}

void Rectangle::move(int dx, int dy)
{
    // All four first: a move that fails must not leave half of it done.
    const int newX0 = toInt(static_cast<long long>(x0) + dx);
    const int newY0 = toInt(static_cast<long long>(y0) + dy);
    const int newX1 = toInt(static_cast<long long>(x1) + dx);
    const int newY1 = toInt(static_cast<long long>(y1) + dy);
    x0 = newX0;
    y0 = newY0;
    x1 = newX1;
    y1 = newY1;
}
