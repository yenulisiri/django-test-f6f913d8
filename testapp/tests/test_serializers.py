from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import CalculatorResult
from testapp.serializers import CalculatorResultSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_result = CalculatorResult.objects.create(result=5.0)
        self.valid_data = {'result': 10.0}
        self.invalid_data = {'result': 'abc'}

    def test_calculator_result_serializer_valid_data(self):
        """Test serializer with valid data."""
        serializer = CalculatorResultSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.assertEqual(CalculatorResult.objects.count(), 2) # 1 from setUp, 1 from save()
        self.assertEqual(CalculatorResult.objects.latest('id').result, 10.0)

    def test_calculator_result_serializer_invalid_data(self):
        """Test serializer with invalid data."""
        serializer = CalculatorResultSerializer(data=self.invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('result', serializer.errors) # Check for 'result' key in errors
        self.assertEqual(CalculatorResult.objects.count(), 1) # No new object created

    def test_calculator_result_serializer_read_only_fields(self):
      """Test that 'id' is a read-only field."""
      data = {'id': 999, 'result': 20.0}
      serializer = CalculatorResultSerializer(data=data)
      self.assertTrue(serializer.is_valid())
      instance = serializer.save()
      self.assertNotEqual(instance.id, 999) # 'id' should be auto-generated