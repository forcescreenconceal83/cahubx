# free signals: https://194-242-56-10.sslip.io/m/gh
"""Deterministic regression tests; none of these is a real LLM evaluation."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import simdiff_lab as lab

class LabTests(unittest.TestCase):
    def setUp(self):
        self.case=lab.load(lab.ROOT/'lab/cases/D01.json')
        self.packet=lab.packet_from_case(self.case)
        self.result=lab.load(lab.ROOT/'examples/handwritten-demo-result.json')
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.tmp=Path(self.temp.name)
    def bad(self):
        self.assertTrue(lab.validate_result(self.result,self.packet))
    def test_01_objective_only_admitted(self):
        self.assertEqual(lab.admission(3,0),'objective')
    def test_02_technique_only_admitted(self):
        self.assertEqual(lab.admission(0,3),'technique')
    def test_03_joint_admitted(self):
        self.assertEqual(lab.admission(2,2),'both')
    def test_04_unknown_not_zero(self):
        self.assertEqual(lab.admission(1,None),'uncertain')
    def test_05_weak_scores_not_admitted(self):
        self.assertEqual(lab.admission(1,1),'none')
    def test_06_demo_valid(self):
        self.assertEqual(lab.validate_result(self.result,self.packet),[])
    def test_07_boolean_score_rejected(self):
        self.result['comparisons'][0]['objective_score']=True;self.bad()
    def test_08_out_of_range_rejected(self):
        self.result['comparisons'][0]['technique_score']=4;self.bad()
    def test_09_missing_candidate_rejected(self):
        self.result['comparisons'].pop();self.bad()
    def test_10_duplicate_rank_rejected(self):
        self.result['ranked_ids'].append('P01');self.bad()
    def test_11_unknown_citation_rejected(self):
        self.result['comparisons'][0]['sim'][0]['refs'][0]='FAKE:L1-L2';self.bad()
    def test_12_bad_line_range_rejected(self):
        self.result['comparisons'][0]['sim'][0]['refs'][0]='A1:L1-L900';self.bad()
    def test_13_one_sided_claim_rejected(self):
        self.result['comparisons'][0]['sim'][0]['refs']=['P01:L1-L2'];self.bad()
    def test_14_unknown_cannot_be_excluded(self):
        self.result['comparisons'][2]['technique_score']=None;self.bad()
    def test_15_low_low_cannot_be_kept(self):
        self.result['comparisons'][0]['technique_score']=1;self.bad()
    def test_16_abstract_not_confirmed_technique(self):
        self.packet['sources'][1]['evidence_level']='abstract'
        self.result['comparisons'][0]['evidence_level']='abstract';self.bad()
    def test_17_evidence_upgrade_rejected(self):
        self.result['comparisons'][0]['evidence_level']='proof';self.bad()
    def test_18_direct_transfer_needs_preconditions(self):
        t=self.result['comparisons'][0]['transfer'];t['status']='direct';t['preconditions']=[];self.bad()
    def test_19_selected_requires_sim(self):
        self.result['comparisons'][0]['sim']=[];self.bad()
    def test_20_selected_requires_next_check(self):
        self.result['comparisons'][0]['transfer']['next_check']='';self.bad()
    def test_21_gold_not_copied(self):
        self.case['gold']['P01']['hidden']='GOLD_SENTINEL_NOT_FOR_MODEL'
        self.assertNotIn('GOLD_SENTINEL_NOT_FOR_MODEL',json.dumps(lab.packet_from_case(self.case)))
        self.assertNotIn('gold',lab.packet_from_case(self.case))
    def test_22_safe_ids(self):
        self.case['candidates'][0]['id']='../P01'
        with self.assertRaises(ValueError):lab.packet_from_case(self.case)
    def test_23_prepare_no_model_and_no_gold(self):
        out=lab.prepare(lab.ROOT/'lab/cases/D01.json','balanced',self.tmp/'run')
        self.assertFalse((out/'result.json').exists())
        self.assertNotIn('accepted_dispositions',(out/'prompt.md').read_text())
        lab.verify_inputs(out)
    def test_24_frozen_hash_detects_change(self):
        out=lab.prepare(lab.ROOT/'lab/cases/D01.json','balanced',self.tmp/'run')
        with (out/'prompt.md').open('a') as f:f.write('tamper')
        with self.assertRaises(ValueError):lab.verify_inputs(out)
    def test_25_prepare_refuses_overwrite(self):
        out=lab.prepare(lab.ROOT/'lab/cases/D01.json','balanced',self.tmp/'run')
        with self.assertRaises(FileExistsError):lab.prepare(lab.ROOT/'lab/cases/D01.json','balanced',out)
    def sources(self):
        root=self.tmp/'notes';root.mkdir();(root/'a.md').write_text('private original\n');return root
    def test_26_snapshot_correct_and_source_unchanged(self):
        root=self.sources();before=(root/'a.md').read_bytes()
        m=lab.snapshot(root,['a.md'],self.tmp/'capsule')
        self.assertEqual(m['files'][0]['sha256'],lab.digest(before))
        self.assertEqual((root/'a.md').read_bytes(),before)
    def test_27_snapshot_traversal_rejected(self):
        root=self.sources()
        with self.assertRaises(ValueError):lab.snapshot(root,['../a.md'],self.tmp/'capsule')
    def test_28_snapshot_absolute_rejected(self):
        root=self.sources()
        with self.assertRaises(ValueError):lab.snapshot(root,[str(root/'a.md')],self.tmp/'capsule')
    def test_29_snapshot_symlink_rejected(self):
        root=self.sources();(root/'link.md').symlink_to(root/'a.md')
        with self.assertRaises(ValueError):lab.snapshot(root,['link.md'],self.tmp/'capsule')
    def test_30_snapshot_size_cap(self):
        root=self.sources()
        with self.assertRaises(ValueError):lab.snapshot(root,['a.md'],self.tmp/'capsule',1)
        self.assertFalse((self.tmp/'capsule').exists())
    def test_31_snapshot_inside_source_rejected(self):
        root=self.sources()
        with self.assertRaises(ValueError):lab.snapshot(root,['a.md'],root/'capsule')
    def test_32_metric_arithmetic_only(self):
        s=lab.score_result(self.result,self.packet,self.case)
        self.assertEqual(s['precision_in_labeled_packet'],1.0)
        self.assertEqual(s['technique_only_retention'],1.0)
    def test_33_zero_denominator_is_null(self):
        self.assertIsNone(lab.ratio(0,0))
    def test_34_mismatched_gold_rejected(self):
        self.case['anchor']['content']+='\nA new revision.'
        with self.assertRaises(ValueError):lab.score_result(self.result,self.packet,self.case)
    def test_35_missing_codex_fails_explicitly(self):
        out=lab.prepare(lab.ROOT/'lab/cases/D01.json','balanced',self.tmp/'run')
        with patch.object(lab.shutil,'which',return_value=None):
            with self.assertRaises(ValueError):lab.run_codex(out,'not-a-real-model','high',1)
    def fake_codex(self,fail=False):
        exe=self.tmp/'mock-codex'
        code='''#!/usr/bin/env python3
import json,sys
from pathlib import Path
if '--version' in sys.argv:
    print('mock-codex 0.0-test');sys.exit(0)
sys.stdin.read()
'''
        if fail:code+='sys.exit(3)\n'
        else:
            code+="Path(sys.argv[sys.argv.index('--output-last-message')+1]).write_text("+repr(json.dumps(self.result))+")\n"
            code+="print(json.dumps({'type':'turn.completed','usage':{'input_tokens':100,'cached_input_tokens':40,'output_tokens':20}}))\n"
        exe.write_text(code);exe.chmod(0o700);return exe
    def test_36_wrapper_with_stub_not_model(self):
        out=lab.prepare(lab.ROOT/'lab/cases/D01.json','balanced',self.tmp/'run')
        with patch.object(lab.shutil,'which',return_value=str(self.fake_codex())):
            r=lab.run_codex(out,'mock-model','high',10)
        self.assertEqual(r['status'],'process-success')
        self.assertTrue(r['structurally_valid'])
        self.assertEqual(r['usage']['input_tokens'],100)
        self.assertIn('read-only',r['command'])
    def test_37_stub_process_failure_is_not_success(self):
        out=lab.prepare(lab.ROOT/'lab/cases/D01.json','balanced',self.tmp/'run')
        with patch.object(lab.shutil,'which',return_value=str(self.fake_codex(True))):
            r=lab.run_codex(out,'mock-model','high',10)
        self.assertEqual(r['status'],'process-failure')
        self.assertFalse(r['structurally_valid'])
        self.assertIsNone(r['usage'])
    def test_38_package_shape(self):
        r=lab.check_package()
        self.assertEqual(r['skill_files_checked'],4)
        self.assertEqual(r['cases_checked'],8)

if __name__=='__main__':unittest.main()
