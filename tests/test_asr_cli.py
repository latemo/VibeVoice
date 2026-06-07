import subprocess
import sys
import unittest
from pathlib import Path


class AsrCliTest(unittest.TestCase):
    def test_asr_inference_help_works_without_xpu_backend(self):
        repo_root = Path(__file__).resolve().parents[1]
        script = repo_root / "demo" / "vibevoice_asr_inference_from_file.py"

        result = subprocess.run(
            [sys.executable, str(script), "--help"],
            cwd=repo_root,
            text=True,
            capture_output=True,
            timeout=60,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--device", result.stdout)


if __name__ == "__main__":
    unittest.main()
