import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/bitrix24-on-premise/scripts"))
from inspect_kb_article import check, WORD


class ArticleTests(unittest.TestCase):
    def test_preserves_body_and_excludes_separate_word_title(self):
        ns = WORD[1:-1]
        with tempfile.TemporaryDirectory() as work:
            doc = Path(work) / "sample.docx"
            with ZipFile(doc, "w") as z:
                z.writestr("word/document.xml", f'<w:document xmlns:w="{ns}"><w:body><w:p><w:pPr><w:pStyle w:val="Title"/></w:pPr><w:r><w:t>Title</w:t></w:r></w:p><w:p><w:r><w:t>A B</w:t></w:r></w:p></w:body></w:document>')
                z.writestr("word/_rels/document.xml.rels", '<Relationships><Relationship TargetMode="External"/></Relationships>')
            report = check(doc, ["search term"], True)
            self.assertEqual(report["body_chars"], 2)
            self.assertEqual(report["external_relationships"], 1)
            self.assertTrue(report["issues"])

    def test_tags_belong_to_metadata(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "guide.md"
            path.write_text("# Onboarding\nBody #topic", encoding="utf-8")
            self.assertTrue(check(path, [])["issues"])
            self.assertTrue(check(path, ["topic", "Topic"])["issues"])
            self.assertFalse(check(path, ["topic"])["issues"])
