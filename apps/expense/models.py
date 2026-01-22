from django.db import models

class Expense(models.Model):
    FIXED = "fixed"
    VARIABLE = "variable"

    TYPE_CHOICES = [
        (FIXED, "Fixed"),
        (VARIABLE, "Variable"),
    ]

    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateField()

    category = models.ForeignKey(
        "ExpenseCategory",
        on_delete=models.PROTECT
    )
    expense_type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES
    )

    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class ExpenseCategory(models.Model):
    name = models.CharField(max_length=50, unique=True)
