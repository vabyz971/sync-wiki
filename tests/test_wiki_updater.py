import unittest
from unittest.mock import patch, MagicMock
from src.wiki import update_wiki_page

class TestWikiUpdater(unittest.TestCase):
    @patch('src.wiki_updater.Site')
    def test_update_wiki_page(self, mock_site):
        # Setup
        mock_page = MagicMock()
        mock_site.return_value.pages.__getitem__.return_value = mock_page

        # Execute
        update_wiki_page("TestPage", "return {'test'}")
        # Assert
        mock_page.save.assert_called_once_with("Automatic update from Google Sheet: TestPage")

if __name__ == '__main__':
    unittest.main()
