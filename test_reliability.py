import unittest
from reliability import append, verify, gate, head, validate_knowledge

class Tests(unittest.TestCase):
    def setUp(self):
        self.chain = append(append([], {"run":1}), {"run":2})
    def test_chain(self): self.assertTrue(verify(self.chain))
    def test_mutation(self):
        self.chain[0]["payload"]["run"]=3
        self.assertFalse(verify(self.chain))
    def test_reorder(self): self.assertFalse(verify(self.chain[::-1]))
    def test_truncation(self): self.assertFalse(verify(self.chain[:-1], head(self.chain)))
    def test_wrong_anchor(self): self.assertFalse(verify(self.chain, "0"*64))
    def test_anchor(self): self.assertTrue(verify(self.chain, head(self.chain)))
    def test_snapshot(self):
        p={"run":1}; c=append([],p); p["run"]=99
        self.assertEqual(c[0]["payload"]["run"],1)
    def test_malformed(self):
        for c in (None,{},[None],[{"hash":"x"}],[dict(self.chain[0],payload=float("nan"))]):
            with self.subTest(c=c): self.assertFalse(verify(c))
    def test_invalid_append(self):
        with self.assertRaises(ValueError): append([{}],1)
    def test_gate_pass(self): self.assertTrue(gate([1,2],[2,3])["passed"])
    def test_gate_fail(self): self.assertFalse(gate([1,2],[0,1])["passed"])
    def test_tolerance(self): self.assertTrue(gate([1,2],[.75,1.75],.25)["passed"])
    def test_invalid(self):
        for a,b,t in [([],[],0),([1],[],0),([float("nan")],[1],0),([1],[2],-1),([True],[1],0),([-1e308],[1e308],0)]:
            with self.subTest(a=a,b=b,t=t):
                with self.assertRaises(ValueError): gate(a,b,t)
    def test_knowledge_valid(self): self.assertTrue(validate_knowledge({"a":["b"],"b":[]})["passed"])
    def test_knowledge_missing(self): self.assertEqual(validate_knowledge({"a":["b","b"]})["missing"],[["a","b"]])
    def test_knowledge_malformed(self):
        with self.assertRaises(ValueError): validate_knowledge({"a":"b"})

if __name__ == "__main__": unittest.main()
