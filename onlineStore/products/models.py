from django.db import models



# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    image = models.CharField(max_length=100, null=True, blank=True)
    stock = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()

    def __str__(self):
        return f"{self.name}"
