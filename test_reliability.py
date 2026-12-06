import unittest
from reliability import append, verify, gate

class Tests(unittest.TestCase):
    def test_chain(self):
        c=append(append([], {"run":1}), {"run":2})
        self.assertTrue(verify(c))
        c[0]["payload"]["run"]=3
        self.assertFalse(verify(c))
    def test_reorder(self):
        c=append(append([], 1), 2)
        self.assertFalse(verify(c[::-1]))
    def test_gate(self):
        self.assertTrue(gate([1,2],[2,3])["passed"])
        self.assertFalse(gate([1,2],[0,1])["passed"])
    def test_invalid(self):
        for a,b in [([],[]),([1],[]),([float("nan")],[1])]:
            with self.assertRaises(ValueError): gate(a,b)
if __name__ == "__main__": unittest.main()
