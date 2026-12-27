import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from backend import database
from backend.llm import answer

class AtlasTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db_patch = patch.object(database, "DB", Path(self.tmp.name) / "test.sqlite3")
        self.db_patch.start()
        database.initialize()

    def tearDown(self):
        self.db_patch.stop()
        self.tmp.cleanup()

    def test_seed_and_search(self):
        database.initialize()
        with database.connect() as conn:
            self.assertGreaterEqual(len(database.search(conn, "")), 30)
            self.assertGreaterEqual(len(database.search(conn, "Monastir")), 2)
            self.assertEqual(database.search(conn, "بن عياد")[0]["name"], "Ben Ayed")
            self.assertEqual(database.search(conn, "' OR 1=1 --"), [])

    def test_profile_and_local_answer(self):
        with database.connect() as conn:
            item = database.profile(conn, 1)
            self.assertTrue(item["claims"][0]["url"].startswith("https://"))
            self.assertIsNone(database.profile(conn, 999))
        with patch.dict("os.environ", {"OPENAI_API_KEY": ""}):
            self.assertEqual(answer(item, "History?")["mode"], "local")
