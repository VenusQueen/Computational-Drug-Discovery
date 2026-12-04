import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from descriptors import describe,run

class DescriptorTests(unittest.TestCase):
    def test_ethanol(self):
        r=describe("CCO")
        self.assertEqual(r["formula"],"C2H6O")
        self.assertAlmostEqual(r["molecular_weight"],46.069,places=2)
        self.assertEqual((r["hbd"],r["hba"]),(1,1))
    def test_benzene(self):
        r=describe("c1ccccc1")
        self.assertEqual(r["formula"],"C6H6")
        self.assertEqual(r["tpsa"],0.)
    def test_equivalent_smiles(self):
        a,b=describe("OCC"),describe("CCO")
        self.assertEqual(set(a),set(b))
        for key in a:
            if isinstance(a[key],float):
                self.assertAlmostEqual(a[key],b[key],places=10,msg=key)
            else:
                self.assertEqual(a[key],b[key],msg=key)
    def test_invalid(self):
        for s in ("","invalid","CC.O"):
            with self.assertRaises(ValueError):describe(s)
    def test_rule_of_five(self):
        self.assertEqual(describe("C"*50)["rule_of_five_violations"],2)
    def test_pipeline(self):
        with tempfile.TemporaryDirectory() as d:
            rows=run("examples/molecules.csv",d)
            self.assertEqual(len(rows),6)
            for name in ("descriptors.csv","molecule_panel.png","version.txt"):
                self.assertGreater((Path(d)/name).stat().st_size,0)
if __name__=="__main__":unittest.main()
