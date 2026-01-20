from django.db import models

class Mortgage(models.Model):
    initial_amount = models.DecimalField(max_digits=12, decimal_places=2)
    interest_rate = models.FloatField()
    number_of_months = models.IntegerField()
    start_date = models.DateField()

class Overpayment(models.Model):
    mortgage = models.ForeignKey(Mortgage, on_delete=models.CASCADE)
    date = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
