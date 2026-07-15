from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200)
    price_cents = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
