import unittest
import calc
import analysis

class Testanalysis(unittest.TestCase):
    def test_parseTree(self):
        self.assertEqual("100->val2->v2->res->900", analysis.parseTree(calc.simpleCalculator()))