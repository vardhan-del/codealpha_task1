from django.test import TestCase

from .forms import ReportForm


class ReportFormWordCountTests(TestCase):
    def test_content_within_word_limit_is_valid(self):
        data = {
            "student_name": "Aisha Rahman",
            "roll_number": "RBT-2045",
            "title": "AI in Industrial Robotics",
            "topic": "manufacturing",
            "content": " ".join(["word"] * 1750),
            "references": "Reference 1",
        }

        form = ReportForm(data=data)

        self.assertTrue(form.is_valid(), form.errors)

    def test_content_below_minimum_is_invalid(self):
        data = {
            "student_name": "Aisha Rahman",
            "roll_number": "RBT-2045",
            "title": "AI in Industrial Robotics",
            "topic": "manufacturing",
            "content": " ".join(["word"] * 1200),
            "references": "Reference 1",
        }

        form = ReportForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)
        self.assertIn("1500", form.errors["content"][0])
        self.assertIn("2000", form.errors["content"][0])

    def test_content_above_maximum_is_invalid(self):
        data = {
            "student_name": "Aisha Rahman",
            "roll_number": "RBT-2045",
            "title": "AI in Industrial Robotics",
            "topic": "manufacturing",
            "content": " ".join(["word"] * 2200),
            "references": "Reference 1",
        }

        form = ReportForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)
        self.assertIn("1500", form.errors["content"][0])
        self.assertIn("2000", form.errors["content"][0])
