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

    portfolio_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        unique=True
    )


class InvestmentTransaction(models.Model):
    BUY = "buy"
    SELL = "sell"
    DEPOSIT = "deposit"
    WITHDRAW = "withdraw"

    TYPE_CHOICES = [
        (BUY, "Buy"),
        (SELL, "Sell"),
        (DEPOSIT, "Deposit"),
        (WITHDRAW, "Withdraw"),
    ]

    portfolio = models.ForeignKey(
        "Portfolio",
        on_delete=models.CASCADE
    )

    instrument = models.ForeignKey(
        "Instrument",
        null=True,
        blank=True,
        on_delete=models.PROTECT
    )

    transaction_type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES
    )

    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=4,
        null=True,
        blank=True
    )

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    date = models.DateField()


class Instrument(models.Model):
    symbol = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    instrument_type = models.CharField(max_length=50)


def balance(self):
    return sum(t.amount for t in self.transactions.all())
