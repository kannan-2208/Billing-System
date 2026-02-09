from django.db import models


class Product(models.Model):
    name=models.CharField(max_length=50)
    product_id=models.CharField(max_length=25,unique=True)
    stock=models.IntegerField()
    price=models.FloatField()
    tax_percentage=models.FloatField()
    
    def __str__(self):
        return self.name
    
    
class Bill(models.Model):
    customer_email=models.EmailField()
    total_amount=models.FloatField()
    paid_amount=models.FloatField()
    created_at=models.DateTimeField(auto_now_add=True)
    
    
    def __str__(self):
        return self.customer_email
    
class BillItem(models.Model):
    bill=models.ForeignKey(Bill,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    
class Denomination(models.Model):
    value = models.IntegerField(unique=True)
    count = models.IntegerField()
