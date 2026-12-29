import unittest
from datetime import date

from cspt.config import CourseDates, expand_range


class TestCourseDates(unittest.TestCase):
    def test_last_meeting_is_included(self):
        thursday = date(2025, 12, 4)
        tuesday = date(2025, 12, 9)
        self.assertEqual(expand_range(thursday, tuesday, [1, 3]), [thursday, tuesday])

    def test_last_day_still_uses_weekday_filter(self):
        tuesday = date(2025, 12, 9)
        self.assertEqual(expand_range(tuesday, date(2025, 12, 10), [1, 3]), [tuesday])

    def test_one_day_range(self):
        tuesday = date(2025, 12, 9)
        self.assertEqual(expand_range(tuesday, tuesday, [1, 3]), [tuesday])

    def test_single_date_exception(self):
        monday = date(2025, 12, 8)
        self.assertEqual(expand_range(monday), [monday])

    def test_break_includes_its_last_day(self):
        class Calendar(CourseDates):
            first_day = date(2025, 12, 1)
            last_day = date(2025, 12, 9)
            meeting_days = [1, 3]
            no_class_ranges = [(date(2025, 12, 1), date(2025, 12, 4))]
            date_substitutes = {}

        self.assertEqual(Calendar().class_meetings, [date(2025, 12, 9)])
