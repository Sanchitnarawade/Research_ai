from django.test import TestCase

# Create your tests here.
from .services.serper_service import SerperService
from .services.ai_service import AIService


class BasicServiceTests(TestCase):

    def test_serper_search(self):
        """
        Basic test to check Serper API response structure
        """
        result = SerperService.search("Microsoft")

        self.assertIn("organic", result)

    def test_ai_json_parsing(self):
        """
        Test AI JSON safety parser
        """
        sample_text = '{"name": "test", "value": 123}'

        parsed = AIService.safe_json_parse(sample_text)

        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["name"], "test")