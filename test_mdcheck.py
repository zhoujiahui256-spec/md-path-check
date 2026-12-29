from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from mdcheck import missing


class Check(unittest.TestCase):
    def check(self, text, expected):
        with TemporaryDirectory() as folder:
            doc = Path(folder) / "notes.md"
            (doc.parent / "a b.png").touch()
            doc.write_text(text, encoding="utf-8")
            self.assertEqual(list(missing(doc)), expected)

    def test_missing(self):
        self.check("Title\n![x](lost.png) [y](lost.md)", [(2, "lost.png"), (2, "lost.md")])

    def test_local(self):
        self.check("![x](a%20b.png) [y](notes.md?q=1#top)", [])

    def test_skip(self):
        self.check("[x](https://example.org) [y](#here) [z](/root)", [])

    def test_code(self):
        self.check("`[x](skip)`\n~~~py\n[x](skip)\n~~~\n[x](gone)", [(5, "gone")])
