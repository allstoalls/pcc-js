"""Regression checks for the linked renderer's context factory."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from pcc_js.runtime._support import _Context


class NativeServices(unittest.TestCase):
    def test_wake_and_cleanup_without_process_modules(self):
        with patch.dict(sys.modules, {'select': None, 'subprocess': None}):
            a = _Context(True)
            b = _Context()
            try:
                self.assertGreater(a._native.clock('wall'), 0)
                self.assertGreaterEqual(a._native.clock('elapsed'), 0)
                self.assertTrue(a._native.wake_signal())
                self.assertEqual(a._native.wake_epoch(), 1)
                self.assertEqual(b._native.wake_epoch(), 0)
                self.assertEqual(a._native.wake_wait(0), 1)
                self.assertEqual(a._native.wake_until(1, 0), 1)
                self.assertEqual(a._native.child_start('', [], [], '/')[0], 'EINVAL')
                with self.assertRaises(ImportError):
                    a._native.child_start('/bin/true', [], [], '/')
                a.close()
                self.assertTrue(b._native.wake_signal())
                self.assertEqual(b._native.wake_epoch(), 1)
            finally:
                a.close()
                b.close()

    def test_file_ownership_and_cleanup(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'test.bin'
            a, b = _Context(), _Context()
            try:
                status, key = a._native.file_open(str(path), 0o600, 'CreateOrTruncate')
                self.assertEqual(status[0], '')
                self.assertIsNone(b._native.file_capture(key, False))
                file = a._native.file_capture(key, False)
                self.assertEqual(a._native.file_write(file, b'native!')[2], 7)
                a.close()
                self.assertIsNone(a._native.file_capture(key, False))
                self.assertEqual(path.read_bytes(), b'native!')
            finally:
                a.close()
                b.close()


if __name__ == '__main__':
    unittest.main()
