from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import CalculatorResult

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculator_result_creation(self):
        """Test creating a CalculatorResult instance."""
        result = CalculatorResult.objects.create(result=10.5)
        self.assertEqual(result.result, 10.5)
        self.assertIsInstance(result, CalculatorResult)
        self.assertEqual(str(result), "10.5")  # Test __str__ method

    def test_calculator_result_default_value(self):
        """Test the default value of the result field."""
        result = CalculatorResult.objects.create()  # No result provided
        self.assertEqual(result.result, 0.0)