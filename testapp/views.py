from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import CalculatorResult
from .serializers import CalculatorResultSerializer

class CalculatorAPIView(APIView):
    """
    API endpoint for performing basic calculator operations.
    """

    def get(self, request):
        """
        Retrieves the current calculator result.
        """
        try:
            result_obj = CalculatorResult.objects.latest('id')  # Assuming you want the latest
            serializer = CalculatorResultSerializer(result_obj)
            return Response(serializer.data)
        except CalculatorResult.DoesNotExist:
            new_result = CalculatorResult.objects.create(result=0.0)
            serializer = CalculatorResultSerializer(new_result)
            return Response(serializer.data, status=status.HTTP_201_CREATED)


    def post(self, request):
        """
        Performs a calculation and updates the calculator result.
        Supported operations: add, subtract, multiply, divide, clear
        """
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not operation or not num1 or not num2:
            return Response({"error": "Operation, num1, and num2 are required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format. num1 and num2 must be numbers."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            result_obj = CalculatorResult.objects.latest('id')
        except CalculatorResult.DoesNotExist:
            result_obj = CalculatorResult.objects.create(result=0.0)

        current_result = result_obj.result

        try:
            if operation == 'add':
                result = num1 + num2
                display_string = f"{num1} + {num2} = {result}"
            elif operation == 'subtract':
                result = num1 - num2
                display_string = f"{num1} - {num2} = {result}"
            elif operation == 'multiply':
                result = num1 * num2
                display_string = f"{num1} * {num2} = {result}"
            elif operation == 'divide':
                if num2 == 0:
                    return Response({"error": "Cannot divide by zero."}, status=status.HTTP_400_BAD_REQUEST)
                result = num1 / num2
                display_string = f"{num1} / {num2} = {result}"
            elif operation == 'clear':
                result = 0.0
                display_string = "Calculator cleared"
            else:
                return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

            new_result_obj = CalculatorResult.objects.create(result=result)
            serializer = CalculatorResultSerializer(new_result_obj)

            return Response({"result": serializer.data['result'], "display": display_string}, status=status.HTTP_200_OK)


        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)