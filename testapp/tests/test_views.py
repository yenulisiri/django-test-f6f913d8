import json
from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import CalculatorResult

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')
        self.client.force_authenticate(user=self.user)  # No authentication needed, but good practice

    def test_get_calculator_result_success(self):
        """Test GET request retrieves the latest calculator result."""
        CalculatorResult.objects.create(result=25.0)
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 25.0)

    def test_get_calculator_result_no_existing_result(self):
        """Test GET request when no calculator result exists."""
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED) # Changed to 201
        self.assertEqual(response.data['result'], 0.0)
        self.assertEqual(CalculatorResult.objects.count(), 1)

    def test_post_add_operation_success(self):
        """TC001: Add two positive floats"""
        data = {'operation': 'add', 'num1': 2.5, 'num2': 3.7}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 6.2)

    def test_post_add_negative_floats_success(self):
        """TC002: Add two negative floats"""
        data = {'operation': 'add', 'num1': -2.5, 'num2': -3.7}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -6.2)

    def test_post_add_invalid_input(self):
        """TC003: Reject addition of non-numeric input"""
        data = {'operation': 'add', 'num1': 'abc', 'num2': 3.7}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])

    def test_post_add_missing_parameter(self):
        """TC004: Reject addition when a parameter is missing"""
        data = {'operation': 'add', 'num1': 2.5}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Operation, num1, and num2 are required", response.data['error'])

    def test_post_subtract_success(self):
      """TC001: Subtract two positive floats"""
      data = {'operation': 'subtract', 'num1': 10.5, 'num2': 5.2}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['result'], 5.3)

    def test_post_subtract_negative_from_positive_success(self):
      """TC002: Subtract a negative float from a positive float"""
      data = {'operation': 'subtract', 'num1': 7.8, 'num2': -2.1}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['result'], 9.9)

    def test_post_subtract_invalid_input(self):
      """TC003: Reject subtraction with non-numeric input"""
      data = {'operation': 'subtract', 'num1': 'abc', 'num2': 5.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
      self.assertIn("Invalid number format", response.data['error'])

    def test_post_subtract_missing_operand(self):
      """TC004: Reject subtraction with missing operand"""
      data = {'operation': 'subtract', 'num1': 10.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
      self.assertIn("Operation, num1, and num2 are required", response.data['error'])

    def test_post_multiply_two_positive_floats(self):
        """TC001: Multiply two positive floating-point numbers"""
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 4.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

    def test_post_multiply_positive_and_negative_floats(self):
        """TC002: Multiply a positive and a negative floating-point number"""
        data = {'operation': 'multiply', 'num1': 3.2, 'num2': -2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -6.4)

    def test_post_multiply_invalid_operand1(self):
        """TC003: Reject multiplication when operand1 is not a number"""
        data = {'operation': 'multiply', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])

    def test_post_multiply_invalid_operand2(self):
        """TC004: Reject multiplication when operand2 is not a number"""
        data = {'operation': 'multiply', 'num1': 5.0, 'num2': 'xyz'}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])

    def test_post_divide_valid_division(self):
      data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['result'], 5.0)

    def test_post_divide_large_number(self):
      data = {'operation': 'divide', 'num1': 1.0, 'num2': 1000000000.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['result'], 1.0e-09)

    def test_post_divide_by_zero(self):
      data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
      self.assertIn("Cannot divide by zero", response.data['error'])

    def test_post_divide_invalid_numerator(self):
      data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
      self.assertIn("Invalid number format", response.data['error'])

    def test_post_clear_operation(self):
        data = {'operation': 'clear', 'num1': 10.0, 'num2': 2.0} #num1 and num2 are ignored for clear
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_persist_valid_calculation_result(self):
        """TC001: Persist Valid Calculation Result"""
        data = {'operation': 'add', 'num1': 10, 'num2': 5}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        result = CalculatorResult.objects.latest('id').result
        self.assertEqual(result, 15.0)

    def test_retrieve_existing_calculation_result(self):
        """TC002: Retrieve Existing Calculation Result"""
        CalculatorResult.objects.create(result=20.0)

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 20.0)

    def test_invalid_operation(self):
        """TC003: Reject Invalid Calculation Result (NaN) - Simulating an error"""
        data = {'operation': 'invalid', 'num1': 10, 'num2': 0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid operation", response.data['error'])