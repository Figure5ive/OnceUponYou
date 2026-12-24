import unittest
from unittest.mock import patch

from backend.history import get_historical_events


class HistoryTests(unittest.TestCase):
    def test_tar_bort_mellanslag_och_dubbletter(self):
        """Samma händelse ska visas bara en gång."""
        with patch("backend.history.requests.get") as mock_get:
            mock_get.return_value.json.return_value = {
                "events": [
                    {"year": 2018, "text": " Example "},
                    {"year": 2018, "text": "Example"},
                ]
            }

            result = get_historical_events("2000-03-31")

        self.assertEqual(result, [{"year": 2018, "text": "Example"}])