import unittest
from score_pairs import score_pairs

class TestPairs(unittest.TestCase):
    def setUp(self):
        self.refs=[{"pair_id":"P","side":"before","case_id":"x","known_vulnerable":"true","split":"holdout"},
                   {"pair_id":"P","side":"after","case_id":"y","known_vulnerable":"false","split":"holdout"}]
    def report(self,before,after):
        return {"runs":[{"run_id":"r","arm":"a","scope":"holdout","status":"complete"}],
                "case_results":[{"run_id":"r","case_id":"x","verdict":before},{"run_id":"r","case_id":"y","verdict":after}]}
    def test_correct(self):
        r=score_pairs(self.refs,self.report("confirmed","no_finding"))["runs"][0]
        self.assertEqual(r["correct_pairs"],1)
    def test_uncertain_not_safe(self):
        r=score_pairs(self.refs,self.report("confirmed","insufficient_evidence"))["runs"][0]
        self.assertEqual(r["correct_pairs"],0)
        self.assertEqual(r["fixed_uncertain_or_candidate"],1)
    def test_both_confirmed(self):
        r=score_pairs(self.refs,self.report("confirmed","confirmed"))["runs"][0]
        self.assertEqual(r["correct_pairs"],0)
        self.assertEqual(r["fixed_false_confirmed"],1)
if __name__=="__main__":unittest.main()
