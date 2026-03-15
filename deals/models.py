from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=200)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    current_price = models.DecimalField(max_digits=10, decimal_places=2)
    affiliate_link = models.URLField()
    image_url = models.URLField()
    category = models.CharField(max_length=100)

    def discount_percentage(self):
        if self.original_price > 0:
            return int(((self.original_price - self.current_price) / self.original_price) * 100)
        return 0

    def __str__(self):
        return self.name