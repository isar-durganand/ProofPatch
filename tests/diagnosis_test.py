import json
import sys
import unittest
from pathlib import Path
root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from diagnosis import infer, calculate, expression, GRAMMAR, Example
from repair import read_cases


class DiagnosisTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((root/'evidence/replay.json').read_bytes())
        self.rows = read_cases(self.data)[1]
        self.source = (root/'checkout.js').read_text()

    def test_no_answer_leakage(self):
        for case in self.data['cases']:
            for step in case['steps']:
                for key in ['expected','patched','shortcut']:
                    step.pop(key)
        result = infer(read_cases(self.data)[1],self.source.split('function candidate')[0])
        self.assertIn('+  return cart.current - discount(cart.current, cart.rate);',result['patch'])
        self.assertEqual(result['changed'],['discount basis'])

    def test_counterfactual_mutations(self):
        for program in GRAMMAR:
            if program==('current','current',1):
                continue
            with self.subTest(program=program):
                source = 'function original(cart) {\n  return '+expression(program)+';\n}\n'
                rows = [Example(r.initial,r.current,r.rate,calculate(program,r),r.expected) for r in self.rows]
                result = infer(rows,source)
                self.assertEqual(result['original'],expression(program))
                self.assertEqual(result['replacement'],expression(('current','current',1)))

    def test_clean_baseline(self):
        clean = [Example(r.initial,r.current,r.rate,r.expected,r.expected) for r in self.rows]
        with self.assertRaisesRegex(ValueError,'No failure'):
            infer(clean,self.source)

    def test_unknown_fault(self):
        self.data['cases'][0]['steps'][0]['original'] += 1
        with self.assertRaisesRegex(ValueError,'ambiguous'):
            infer(read_cases(self.data)[1],self.source)

    def test_insufficient_directions(self):
        with self.assertRaisesRegex(ValueError,'Need discounted'):
            infer(self.rows[:4],self.source)

    def test_source_mismatch(self):
        with self.assertRaisesRegex(ValueError,'disagree'):
            infer(self.rows,self.source.replace('cart.initial','cart.current'))

    def test_missing_control(self):
        with self.assertRaises(ValueError):
            read_cases({'cases':self.data['cases'][:3],'unit':'paise'})


if __name__=='__main__':
    unittest.main(verbosity=2)
