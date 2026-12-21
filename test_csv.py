import unittest
from io import StringIO
from check_csv import audit

H = "invoice_id,amount_kopecks,issued\n"

class QualityChecks(unittest.TestCase):
    def test_clean_and_leap_year(self):
        self.assertEqual(audit(StringIO(H + "A,1,2024-02-29\n")), [])
    def test_all_defects_in_a_row(self):
        self.assertEqual(audit(StringIO(H + "A,1,2024-01-02\nA,0,2027-02-29\n")),
                         [(3,"duplicate_id"),(3,"invalid_amount"),(3,"invalid_date")])
    def test_shape(self):
        self.assertEqual(audit(StringIO(H + "A,1\n")),[ (2,"wrong_column_count") ])
    def test_header(self):
        self.assertEqual(audit(StringIO("")),[(1,"unexpected_header")])
    def test_empty_id(self):
        self.assertEqual(audit(StringIO(H + ",3,2026-05-01\n")),[(2,"blank_id")])
    def test_bad_quotes(self):
        self.assertEqual(audit(StringIO(H + '"not closed'))[0][1],"malformed_csv")
