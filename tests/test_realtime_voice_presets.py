import pickle
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from demo.web.app import StreamingTTSService


class RealtimeVoicePresetTest(unittest.TestCase):
    def test_voice_preset_load_falls_back_when_weights_only_rejects_object(self):
        service = StreamingTTSService("unused", device="cpu")
        expected = object()

        with tempfile.TemporaryDirectory() as tmpdir:
            preset_path = Path(tmpdir) / "voice.pt"
            preset_path.write_bytes(b"placeholder")
            service.voice_presets = {"voice": preset_path}

            def load_preset(path, *, map_location, weights_only):
                if weights_only:
                    raise pickle.UnpicklingError("Weights only load failed")
                return expected

            with patch("demo.web.app.torch.load", side_effect=load_preset) as load:
                actual = service._ensure_voice_cached("voice")

        self.assertIs(actual, expected)
        self.assertEqual(load.call_count, 2)


if __name__ == "__main__":
    unittest.main()
