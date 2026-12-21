import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('oom-victims.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        self.check([], 'Killed process 25 (worker) pool) total-vm:8kB, anon-rss:2048kB', 'PID 25 worker) pool 2.0 MiB anonymous RSS')

    def test_json_lines(self):
        args = ['--jsonl']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='Killed process 123 (worker x) total-vm:1kB, anon-rss:10kB',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'pid': 123, 'process': 'worker x', 'anon_rss_kib': 10}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check([], 'Killed process 1 (a b) total-vm:0kB, anon-rss:1024kB', 'PID 1 a b 1.0 MiB anonymous RSS')
        self.check([], 'not killed', '')

if __name__ == '__main__':
    unittest.main()
