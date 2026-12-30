"""Exercise the installed runtime's actual symbol index and root lifecycle."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pcc_js.linked import linked_calls


class LinkedScope(unittest.TestCase):
    def test_function_and_array_roundtrip_with_unicode(self):
        with linked_calls(entry_mode=True) as calls:
            events = []

            def echo(value):
                events.append(calls.core('jsToString', value))
                return value

            fn = calls.callback('echo', 1, echo)
            service = calls.object(echo=fn)
            item = calls.core('jsString', '一🐳')
            vector = calls.array([item])
            first = calls.core('jsGet', vector, '0')
            result = calls.core('jsCallMethod', service, 'echo', calls.arguments([first]))
            self.assertEqual(calls.core('jsToString', result), '一🐳')
            self.assertEqual(events, ['一🐳'])
            handle = calls.handle(lambda: 7)
            self.assertIs(handle.clone(), handle)
            self.assertEqual(handle.invoke(), 7)
            with self.assertRaises(TypeError):
                calls.callback('invalid', -1, echo)
        with self.assertRaisesRegex(ValueError, 'closed'):
            handle.invoke()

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
