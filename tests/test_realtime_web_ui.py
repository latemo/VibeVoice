import re
import unittest
from pathlib import Path


class RealtimeWebUiTest(unittest.TestCase):
    def test_prompt_textarea_uses_placeholder_instead_of_default_spoken_text(self):
        index_html = Path("demo/web/index.html").read_text(encoding="utf-8")

        match = re.search(
            r'<textarea\s+[^>]*id="prompt"[^>]*>(?P<content>.*?)</textarea>',
            index_html,
            flags=re.DOTALL,
        )

        self.assertIsNotNone(match)
        self.assertEqual(match.group("content").strip(), "")
        self.assertIn('placeholder="Enter your text here', match.group(0))

    def test_start_does_not_open_stream_for_empty_prompt(self):
        index_html = Path("demo/web/index.html").read_text(encoding="utf-8")

        match = re.search(
            r"const start = \(\) => \{(?P<body>.*?)\n  \};",
            index_html,
            flags=re.DOTALL,
        )

        self.assertIsNotNone(match)
        start_body = match.group("body")
        self.assertIn("textValue.trim()", start_body)
        self.assertIn("[Error] Enter text before starting playback", start_body)
        self.assertLess(start_body.index("textValue.trim()"), start_body.index("new WebSocket"))


if __name__ == "__main__":
    unittest.main()
