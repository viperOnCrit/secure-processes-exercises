import unittest
import main
class TestFunctions(unittest.TestCase):

    def test_isAll777(self):
        self.assertTrue(main.isAll777(["u1",777, 777, 777, 777, 777, 777, 777]))
        self.assertFalse(main.isAll777(["u2",None, 777, 777, 777, 777, 777, 777]))
    def test_hasAll777(self):
        self.assertTrue(main.isHas777(["u1",777, 777, 777, 777, 777, 777, 777]))
        self.assertTrue(main.isHas777(["u2",None, None, None, None, None, None, 777]))
        self.assertTrue(main.isHas777(["u1",777, 777, 777, 777, 777, 777, 777]))
        self.assertFalse(main.isHas777(["u2",None, None, None, None, None, 444, 555]))
    def test_isAll444(self):
        self.assertTrue(main.isAll444(["u1",444, 444, 444, 444, 444, 444, 444]))
        self.assertFalse(main.isAll444(["u2",None, 444, 444, 444, 444, 444, 444]))
    def test_hasAll444(self):
        self.assertTrue(main.isHas444(["u1",444, 444, 444, 444, 444, 444, 444]))
        self.assertTrue(main.isHas444(["u2",None, None, None, None, None, None, 444]))
        self.assertTrue(main.isHas444(["u1",444, 444, 444, 444, 444, 444, 444]))
        self.assertFalse(main.isHas444(["u2",None, None, None, None, None, 777, 555]))
    def test_isReadPerms(self):
        self.assertTrue(main.isReadPerms(["u1",444, 444, 444, 444, 444, 444, 444]))
        self.assertTrue(main.isReadPerms(["u2",None, None, None, None, None, None, 444]))
        self.assertTrue(main.isReadPerms(["u1",444, 444, 444, 444, 444, 444, 444]))
        self.assertTrue(main.isReadPerms(["u2",None, None, None, None, None, 777, 555]))
        self.assertTrue(main.isReadPerms(["u2",400, None, None, None, None, None, None]))
        self.assertTrue(main.isReadPerms(["u2",500, None, None, None, None, None, None]))
        self.assertTrue(main.isReadPerms(["u2",700, None, None, None, None, None, None]))
        self.assertFalse(main.isReadPerms(["u2",None, None, None, None, None, None, None]))
        self.assertFalse(main.isReadPerms(["u2",222, None, None, None, None, None, None]))
        self.assertFalse(main.isReadPerms(["u2",111, None, None, None, None, None, None]))
        
    def test_isNoPerms(self):
        self.assertTrue(main.isNoPerms(["u2",None, None, None, None, None, None, None]))