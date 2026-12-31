import unittest

import mkdocs.plugins
from mkdocs_nav_enhancements import MkDocsNavEnhancements


class Page(object):
    title = "Original"


class MarkdownTitleTest(unittest.TestCase):
    def test_without_heading_keeps_page_title(self):
        plugin = MkDocsNavEnhancements()
        for text in ("", "   ", "Plain text", "First line\nLast line", "Body\n"):
            page = Page()
            self.assertEqual(plugin.on_page_markdown(text, page, {}), text)
            self.assertEqual(page.title, "Original")

    def test_heading_at_end_of_file(self):
        plugin = MkDocsNavEnhancements()
        for text in ("# Title", "Title\n===", "Body\r\nTitle\r\n---"):
            self.assertEqual(plugin._look_for_title_in_markdown(text), "Title")
