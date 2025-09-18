from django.db import models

# Create your models here.

class ProductListing(models.Model):
    category_roles=[
        ('Electronics', 'Electronics'),
        ('Clothing', 'Clothing'),
        ('Home & kitchen', 'Home & kitchen'),
        ('Books', 'Books'),
        ('Sports & Indoor', 'Sports & Indoor'),
        ('Health & Beauty', 'Health & Beauty'),
        ('Toys & Games', 'Toys & Games'),
        ('Automotive', 'Automotive'),
    ]
    status_choices=[
        ('active', 'active'),
        ('inactive', 'inactive'),
        ('sold out', 'sold out'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    competitor_price = models.DecimalField(max_digits=10, decimal_places=2)
    status=models.CharField(max_length=9, choices=status_choices , default='active')
    number_of_reviews=models.IntegerField(default=0)
    average_rating=models.FloatField(default=0.0)
    category=models.CharField(max_length=20, choices=category_roles, default='Electronics')

    def __str__(self):
        return self.name