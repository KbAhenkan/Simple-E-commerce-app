from django.db import models

# Create your models here.
class Product(models.Model):
    customer_id = models.IntegerField()
    customer_name = models.CharField(max_length=50)
    customer_mobile = models.CharField(max_length=15)
    shipment_address = models.CharField(max_length=40)
    product_name = models.CharField(max_length=30)

