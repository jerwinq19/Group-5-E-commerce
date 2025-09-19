from django.db import models
from django.core.validators import MaxValueValidator

class Product(models.Model):    
    CATEGORY_CHOICES = (
        ('Electronics', 'Electronics'),
        ('Fashion', 'Fashion'),
        ('Beauty & Health', 'Beauty & Health'),
        ('Home & Living', 'Home & Living'),
        ('Groceries & Food', 'Groceries & Food'),
    )
    
    image = models.CharField(max_length=255, default="images/default.jpg")
    product_name = models.CharField(max_length=200)
    description = models.CharField(max_length=250)
    product_price = models.IntegerField(default=0)
    quantity  = models.IntegerField(default=0)
    ratings = models.IntegerField(default=0,validators=[MaxValueValidator(5)])
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    
    def __str__(self):
        return f"{self.product_name} - {self.product_price}₱ - {self.quantity}"