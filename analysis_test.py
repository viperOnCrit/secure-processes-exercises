import unittest
import calc
import analysis

class Testanalysis(unittest.TestCase):
    def test_parseTree(self):
        input_program = 'calc.py' 
        data2track    = -100
        
        self.assertEqual("-100->val2->v2->res->900", analysis.checkFlow( data2track, input_program))

    def test_parseTree_first_argument(self):
        input_program = 'calc.py'
        data2track = 1000

        self.assertEqual("1000->val1->v1->res->900", analysis.checkFlow(data2track, input_program))