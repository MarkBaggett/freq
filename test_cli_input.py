import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from freq import FreqCounter


class InputEncodingTests(unittest.TestCase):
    def check_input(self, encoding):
        with tempfile.TemporaryDirectory() as tmp:
            text = Path(tmp, 'input.txt')
            table = Path(tmp, 'table.freq')
            text.write_bytes('café\n'.encode(encoding))
            result = subprocess.run(
                [sys.executable, str(Path(__file__).with_name('freq.py')),
                 '--create', '--normalfile', str(text), '--bulk', str(text), str(table)],
                env=dict(os.environ, PYTHONIOENCODING='utf-8'), stdout=subprocess.PIPE,
                check=True,
            )
            counter = FreqCounter()
            counter.load(table)
            self.assertEqual(counter['f']['é'], 1)
            self.assertIn('(100.0, 100.0) - café', result.stdout.decode('utf-8'))

    def test_utf8(self):
        self.check_input('utf-8')

    def test_latin1(self):
        self.check_input('latin1')
