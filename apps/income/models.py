from django.db import models

class Income(models.Model):
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateField()

    source = models.ForeignKey(
        "IncomeSource",
        on_delete=models.PROTECT
    )

    description = models.TextField(blank=True)
    is_fixed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
  

class IncomeSource(models.Model):
    name = models.CharField(max_length=100, unique=True)


    