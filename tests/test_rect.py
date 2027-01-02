import inspect
from unittest import TestCase
# from nose2.tools import assert_equal

from temp.rect import Rectangle


class RectangleTest(TestCase):

    def setUp(self):
        self.rectangle = Rectangle(1, 2, 3, 4)

    def test_getLength(self):
        self.assertEqual(self.rectangle.getLength(), 2)

    def test_getHeight(self):
        self.assertEqual(self.rectangle.getHeight(), 2)

    def test_getArea(self):
        self.assertEqual(self.rectangle.getArea(), 4)

    def test_move(self):
        self.rectangle.move(4, 8)
        self.test_getLength()
        self.test_getHeight()
        self.test_getArea()

    def test_result_that_does_not_fit_raises(self):
        with self.assertRaises(OverflowError):
            Rectangle(0, 0, 100000, 100000).getArea()
        with self.assertRaises(OverflowError):
            Rectangle(-2**31, 0, 2**31 - 1, 1).getLength()

    def test_failed_move_changes_nothing(self):
        with self.assertRaises(OverflowError):
            self.rectangle.move(1, 2**31 - 1)
        self.assertEqual((self.rectangle.x, self.rectangle.y), (1, 2))

    def test_method_refuses_another_type_as_self(self):
        for wrong in (None, 3, "text", object()):
            with self.assertRaises(TypeError):
                Rectangle.getArea(wrong)

    def test_signature_is_visible(self):
        self.assertEqual(list(inspect.signature(Rectangle.move).parameters),
                         ["self", "dx", "dy"])
