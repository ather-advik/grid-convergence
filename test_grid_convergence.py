import unittest
from grid_convergence import analyze
class T(unittest.TestCase):
 def test_second_order(self):
  r=analyze([1,.5,.25,.125],[2.25,2.0625,2.015625,2.00390625]); self.assertAlmostEqual(r['observed_order'],2); self.assertAlmostEqual(r['extrapolated_limit'],2)
 def test_bad_ratio(self):
  with self.assertRaises(ValueError): analyze([1,.4,.2],[3,2,1])
 def test_nan_rejected(self):
  with self.assertRaises(ValueError): analyze([1,.5,.25],[1,float('nan'),1])
if __name__=='__main__':unittest.main()
