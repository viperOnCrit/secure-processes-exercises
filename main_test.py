import unittest
class TestFunctions(unittest.TestCase):

    def test_isAll777(self):
        self.assertTrue(isAll777(["u1",777, 777, 777, 777, 777, 777, 777]))
        self.assertFalse(isAll777(["u2",None, 777, 777, 777, 777, 777, 777]))