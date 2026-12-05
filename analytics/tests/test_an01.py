import copy, hashlib, json, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'analytics'))
from ha_rcts_analytics import run
from core.loader import strict_json
from core.validator import require_datetime
from jsonschema import FormatChecker

class Tests(unittest.TestCase):

    def setUp(self):
        self.base = json.loads((ROOT / 'examples/basic-research-session.json').read_text())

    def process(self, data):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'input.json'
            p.write_bytes(data if isinstance(data, bytes) else json.dumps(data).encode())
            before = p.read_bytes()
            r = run(p)
            self.assertEqual(before, p.read_bytes())
            self.assertEqual(r['input_sha256'], hashlib.sha256(before).hexdigest())
            return r

    def test_examples(self):
        count = 0
        for p in (ROOT / 'examples').rglob('*.json'):
            if 'expected-results' in p.parts or (p.name.endswith('.example.json') and p.name != 'checkpoint.example.json'):
                continue
            with self.subTest(p=p):
                r = run(p)
                self.assertEqual(r['eligibility'], 'pre_errl_only')
                self.assertEqual(len(r['contextual']), 39)
                self.assertFalse(r['metrics_available'])
                self.assertEqual(r, run(p))
                count += 1
        self.assertEqual(count, 13)

    def test_bad_json(self):
        for raw in [b'', b'\xff', b'{', b'{"a":1,"a":2}', b'{"a":NaN}', b'{"a":Infinity}', b'{"a":1e999}']:
            with self.subTest(raw=raw):
                self.assertEqual(self.process(raw)['eligibility'], 'blocked')

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run(Path(d) / 'missing')['eligibility'], 'blocked')

    def test_versions(self):
        for k in ['schema_version', 'methodology_version']:
            x = copy.deepcopy(self.base)
            x[k] = 'unsupported'
            self.assertEqual(self.process(x)['eligibility'], 'blocked')

    def test_missing_checker(self):
        with self.assertRaises(RuntimeError):
            require_datetime(FormatChecker(formats=[]))

    def test_structural(self):
        for k, v in [('created_at', 'invalid'), ('checkpoint_id', ' '), ('participants', {})]:
            x = copy.deepcopy(self.base)
            x[k] = v
            self.assertEqual(self.process(x)['structural']['status'], 'fail')

    def test_contextual(self):
        cases = [('P01', lambda x: x['participants'].append(copy.deepcopy(x['participants'][0]))), ('D01', lambda x: x['decisions'][0].update(origin_contribution_id='missing')), ('D03', lambda x: x['decisions'][0]['status_history'][0].update(previous_status='proposed')), ('D06', lambda x: x['decisions'][0]['origin_attribution'].update(participant_ids=['A1'])), ('C01', lambda x: x['contributions'][0].update(decision_ids=[])), ('CP01', lambda x: x.update(previous_checkpoint_id=x['checkpoint_id']))]
        for rule, mutate in cases:
            with self.subTest(rule=rule):
                x = copy.deepcopy(self.base)
                mutate(x)
                r = self.process(x)
                self.assertEqual(r['eligibility'], 'blocked')
                self.assertEqual(next((y['status'] for y in r['contextual'] if y['rule_id'] == 'CV-' + rule)), 'fail')

    def test_unavailable(self):
        r = self.process(self.base)
        m = {x['rule_id']: x['status'] for x in r['contextual']}
        self.assertEqual(m['CV-A01'], 'unavailable')
        self.assertEqual(m['CV-P02'], 'unavailable')
        self.assertEqual(m['CV-REC10'], 'unavailable')
if __name__ == '__main__':
    unittest.main()
