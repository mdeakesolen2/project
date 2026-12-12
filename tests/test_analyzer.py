import unittest
from mc_log_inspector.analyzer import analyze_text

class AnalyzeTextTests(unittest.TestCase):
    def test_counts_levels(self):
        text = "\n".join([
            "[12:00:00] [Server thread/INFO]: Server started",
            "[12:00:01] [Server thread/WARN]: [ExamplePlugin] Something looks odd",
            "[12:00:02] [Server thread/ERROR]: [OtherPlugin] Something failed",
        ])
        result = analyze_text(text)
        self.assertEqual(result.total_lines, 3)
        self.assertEqual(result.info, 1)
        self.assertEqual(result.warnings, 1)
        self.assertEqual(result.errors, 1)
        self.assertEqual(result.plugins["ExamplePlugin"], 1)
        self.assertEqual(result.plugins["OtherPlugin"], 1)

    def test_empty_log(self):
        result = analyze_text("")
        self.assertEqual(result.total_lines, 0)
        self.assertEqual(result.examples, [])

    def test_example_limit(self):
        text = "\n".join(
            f"[12:00:0{i}] [Server thread/WARN]: Warning {i}" for i in range(4)
        )
        result = analyze_text(text, example_limit=2)
        self.assertEqual(len(result.examples), 2)

if __name__ == "__main__":
    unittest.main()
