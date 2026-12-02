import tempfile
import unittest
from pathlib import Path

from recall.core.session import RecallSession
from recall.core.progress import load_progress, save_progress


class TestProgressPersistence(unittest.TestCase):
    def test_progress_is_saved_and_cleared_on_completion(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "session.json"
            settings = {
                "text": "first,second",
                "mode": "typing",
                "unit": "delimiter",
                "language": "text",
                "case_sensitive": True,
                "ignore_whitespace": False,
                "delimiter": ",",
            }
            session = RecallSession(
                ["first", "second"],
                unit="delimiter",
                on_change=lambda current: save_progress(path, current, settings),
            )

            save_progress(path, session, settings)
            session.record_attempt(False)
            session.advance()

            saved = load_progress(path)
            self.assertEqual(saved["current_level"], 2)
            self.assertEqual(saved["attempts"]["1"], 1)
            self.assertEqual(saved["delimiter"], ",")

            session.record_attempt(True)
            session.advance()
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
