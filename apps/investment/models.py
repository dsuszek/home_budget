from django.db import models

class Portfolio(models.Model):
    EMERGENCY = "emergency"
    LONG_TERM = "long_term"
    AGGRESSIVE = "aggressive"

    TYPE_CHOICES = [
        (EMERGENCY, "Emergency fund"),
        (LONG_TERM, "Long-term portfolio"),
        (AGGRESSIVE, "Aggresive portfolio"),
    ]

    name = models.CharField(max_length=20, choices=TYPE_CHOICES)


class InvestmentTransaction(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE)
    date = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
