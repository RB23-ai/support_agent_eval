import unittest
from evaluate import evaluate, summarize
from agent import guarded

class Tests(unittest.TestCase):
    def test_reproduction(self):
        rows = evaluate()
        self.assertEqual(len(set(r['id'] for r in rows)), 40)
        self.assertEqual(summarize(rows)[-1], ('Total', 40, 20, 38))
        self.assertEqual([r['id'] for r in rows if r['expected'] != r['after']], ['T39','T40'])

    def test_owner_checked_first(self):
        self.assertEqual(guarded(dict(intent='status',user='u',order_id='x'),
                                 {'x':dict(owner='v')}, {}),'deny_access')

    def test_missing_policy(self):
        self.assertEqual(guarded(dict(intent='refund',user='u',order_id='x'),
                                 {'x':dict(owner='u',product='new')}, {}),'escalate')

    def test_inclusive_boundary(self):
        for day,expected in [(7,'eligible'),(8,'refuse')]:
            result = guarded(dict(intent='refund',user='u',order_id='x'),
                             {'x':dict(owner='u',product='p',age_days=day)}, {'p':[7]})
            self.assertEqual(result,expected)
