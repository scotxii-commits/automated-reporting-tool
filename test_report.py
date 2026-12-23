import unittest
from report import summarise, render_html
ROWS=[{"product":"A","region":"X","quantity":"2","unit_price":"10"},
      {"product":"B","region":"X","quantity":"1","unit_price":"5"},
      {"product":"bad","region":"Y","quantity":"x","unit_price":"5"}]
class T(unittest.TestCase):
    def test_kpis(self):
        s=summarise(ROWS)
        self.assertEqual((s["total_revenue"],s["orders"],s["average_order"]),(25.0,2,12.5))
        self.assertEqual(s["by_product"]["A"],20.0)
    def test_html(self): self.assertIn("Sales Report",render_html(summarise(ROWS)))
if __name__=="__main__": unittest.main()
