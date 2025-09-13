from django.contrib.auth.models import User
from rest_framework import serializers
from .models import CalculatorResult

class CalculatorResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = CalculatorResult
        fields = ['id', 'result']
        read_only_fields = ['id']