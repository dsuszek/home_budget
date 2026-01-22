from django.db import models

class BudgetPlan(models.Model):
    category = models.ForeignKey(
        "ExpenseCategory",
        on_delete=models.CASCADE
    )

    monthly_limit = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    year = models.PositiveIntegerField()
    month = models.PositiveIntegerField()
