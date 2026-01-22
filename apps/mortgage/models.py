from django.db import models

class Mortgage(models.Model):
    capital = models.DecimalField(max_digits=12, decimal_places=2)
    initial_amount = models.DecimalField(max_digits=12, decimal_places=2)
    interest_rate = models.FloatField()
    number_of_months = models.IntegerField()
    start_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)


class MortgagePayment(models.Model):
    mortgage = models.ForeignKey(
        "Mortgage",
        on_delete=models.CASCADE,
        related_name="payments"
    )

    date = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_overpayment = models.BooleanField(default=False)

def monthly_rate(self):
    return self.interest_rate / 100 / 12

def monthly_payment(self):
    monthly_rate = self.monthly_rate()
    period_months = self.period_months
    capital = self.capital
    return P * (r / (1 - (1 + r) ** -n))

def total_paid(self):
    return sum(p.amount for p in self.payments.all())
