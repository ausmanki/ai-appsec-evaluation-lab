import unittest
from score_unified import unified_score

class UnifiedTest(unittest.TestCase):
    def test_tracks_pairs_and_consistency(self):
        t={}
        for cid,track,pos,pair,side in [
                ("a","synthetic",True,"",""),("b","synthetic",False,"",""),
                ("c","real_world",True,"p","before"),("d","real_world",False,"p","after")]:
            t[cid]={"case_id":cid,"track":track,"positive":pos,"known_vulnerable":str(pos).lower(),
                    "cwe":"CWE-89","category":"test","split":"holdout","pair_id":pair,"side":side}
        runs=[{"run_id":str(i),"arm":"system-a","scope":"all","repeat":i,"status":"complete"} for i in range(1,4)]
        predictions=[]
        for r in runs:
            for c in ["a","c"]:
                v="ruled_out" if c=="a" and r["repeat"]==3 else "confirmed"
                predictions.append({"run_id":r["run_id"],"case_id":c,"cwe":"CWE-89","candidate_detected":True,"verdict":v})
        x=unified_score(t,runs,predictions)
        self.assertEqual(x["runs"][0]["metrics"]["confirmed_tp"],2)
        self.assertEqual(x["runs"][0]["by_track"]["synthetic"]["metrics"]["cases"],2)
        self.assertEqual(x["paired_discrimination"]["runs"][0]["paired_discrimination_rate"],1)
        self.assertEqual(x["arms"][0]["by_track"]["synthetic"]["case_flip_rate"],.5)
        self.assertEqual(x["arms"][0]["by_track"]["real_world"]["case_flip_rate"],0)
        runs[2]["status"]="failed"
        x=unified_score(t,runs,predictions)
        self.assertIsNone(x["arms"][0]["by_track"]["synthetic"]["case_flip_rate"])
        self.assertEqual(x["arms"][0]["by_track"]["real_world"]["operational_recall_lower_bound"], 2/3)
        self.assertIsNone(x["paired_discrimination"]["runs"][2]["metrics"])

if __name__=="__main__": unittest.main()
