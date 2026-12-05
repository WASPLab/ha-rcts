"""Regression checks for diagnostic identity and exclusive creation."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ha_rcts_analytics import _is_same_file, _write_report


class FileSafetyTests(unittest.TestCase):
    def test_identity_and_aliases(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'input.json'
            source.write_text('original')
            self.assertTrue(_is_same_file(source, source))
            self.assertTrue(_is_same_file(source, Path(os.path.relpath(source))))
            hard = source.with_name('hard')
            hard.hardlink_to(source)
            self.assertTrue(_is_same_file(source, hard))
            symbolic = source.with_name('symbolic')
            symbolic.symlink_to(source)
            self.assertTrue(_is_same_file(source, symbolic))
            self.assertEqual(source.read_text(), 'original')

    def test_exclusive_creation(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'input.json'
            source.write_text('original')
            output = source.with_name('output.json')
            self.assertFalse(_is_same_file(source, output))
            # Simulate another process creating the output after the check.
            output.write_text('existing')
            with self.assertRaises(FileExistsError):
                _write_report({}, output)
            self.assertEqual(output.read_text(), 'existing')
            with self.assertRaises(FileExistsError):
                _write_report({}, source)
            self.assertEqual(source.read_text(), 'original')
            new = source.with_name('new.json')
            _write_report({}, new)
            self.assertEqual(new.read_text(), '{}\n')
