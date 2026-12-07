import pathlib
import re
import unittest

from render import PHI_BANNER, issue_card_html, note_card_html

PAYLOAD = '<img src=x onerror=alert(1)>'
APP = pathlib.Path(__file__).resolve().parent.parent / "app.py"


class RenderEscapesUserText(unittest.TestCase):
    def test_issue_card_escapes_every_typed_field(self):
        issue = {k: PAYLOAD for k in ("ts", "mrn", "unit", "bed", "priority", "name", "summary", "category")}
        html = issue_card_html(issue, "urgent")
        self.assertNotIn("<img", html)
        self.assertIn("&lt;img src=x onerror=alert(1)&gt;", html)

    def test_note_card_escapes_author_and_note(self):
        html = note_card_html({"ts": "08:00", "author": PAYLOAD, "note": PAYLOAD})
        self.assertNotIn("<img", html)

    def test_app_renders_cards_only_through_render_module(self):
        source = APP.read_text()
        for line in source.splitlines():
            if "unsafe_allow_html=True" in line and "{" in line:
                self.fail(f"app.py interpolates into unsafe HTML; use render.py: {line.strip()}")
        self.assertRegex(source, r"st\.warning\(PHI_BANNER")

    def test_banner_says_no_phi(self):
        self.assertIn("Do not enter PHI", PHI_BANNER)


if __name__ == "__main__":
    unittest.main()
