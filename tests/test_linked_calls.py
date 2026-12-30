"""Exercise the installed runtime's actual symbol index and root lifecycle."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pcc_js.linked import linked_calls


class LinkedScope(unittest.TestCase):
    def test_receiver_selection_and_retirement(self):
        with linked_calls() as calls:
            value = calls.object(flag=calls.core('jsBoolean', True))
            self.assertTrue(calls.core('jsTruthy', calls.core('jsGet', value, 'flag')))
            self.assertFalse(calls.core('jsTruthy', calls.core('jsGet', value, 'absent')))
            targets = ('pcc_js.runtime','runtime/js/core.ts','jsGet')
            self.assertIs(calls.function(*targets), calls.function(*targets))
            with self.assertRaises(LookupError):
                calls.function(*targets, role='missing')
            with self.assertRaises(LookupError):
                calls.function(targets[0], 'other/core.ts', 'jsGet')
        with self.assertRaisesRegex(ValueError, 'closed'):
            calls.core('jsUndefined')

    def test_independent_roots_survive_an_inner_failure(self):
        with linked_calls() as outer:
            value = outer.core('jsString', 'still alive')
            with self.assertRaises(LookupError):
                with linked_calls() as inner:
                    self.assertIsNot(inner.state, outer.state)
                    inner.core('missingExport')
            self.assertEqual(outer.core('jsToString', value), 'still alive')
            with self.assertRaisesRegex(ValueError,'closed'):
                inner.core('jsUndefined')


if __name__ == '__main__':
    unittest.main()
