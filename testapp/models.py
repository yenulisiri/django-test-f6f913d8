from django.db import models
from django.contrib.auth.models import User

class CalculatorResult(models.Model):
    result = models.FloatField(default=0.0)

    def __str__(self):
        return str(self.result)