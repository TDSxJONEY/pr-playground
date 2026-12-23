import unittest

from app.review_counts import count_outcomes


class ReviewCountTests(unittest.TestCase):
    def test_normalizes_labels_in_one_pass(self):
        outcomes = iter([" Good ", "good", "Needs work", "", "  "])
        self.assertEqual(count_outcomes(outcomes), {"good": 2, "needs work": 1})

    def test_empty_input(self):
        self.assertEqual(count_outcomes([]), {})

    def test_unicode_case_folding(self):
        self.assertEqual(count_outcomes(["Straße", "STRASSE"]), {"strasse": 2})
