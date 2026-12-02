import io
import unittest
from contextlib import redirect_stdout

from freq import FreqCounter


class CounterTests(unittest.TestCase):
    def test_count_sums_only_this_counters_pairs(self):
        first, second = FreqCounter(), FreqCounter()
        first.tally_str('abc', weight=2)
        self.assertEqual(first.count, 4)
        self.assertEqual(second.count, 0)

    def test_verbose_ignore_names_the_actual_pair(self):
        counter = FreqCounter(verbose=True)
        counter.ignorechars = 'xyz'
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(counter.probability('yx'), (0.0, 0.0))
        self.assertIn("Pair 'yx' was ignored", output.getvalue().splitlines())
