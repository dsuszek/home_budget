from django.db import models

class Expense(models.Model):
    FIXED = "fixed"
    VARIABLE = "variable"

    TYPE_CHOICES = [
        (FIXED, "Fixed"),
        (VARIABLE, "Variable"),
    ]

    date = models.DateField()
    category = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    expense_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    note = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return f"{self.category} - {self.amount} PLN"
