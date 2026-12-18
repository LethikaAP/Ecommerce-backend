from django.db import models
class Products(models.Model):
    product_id=models.IntegerField()
    product_name=models.CharField(max_length=100)
    price=models.IntegerField()
    discount=models.IntegerField()
    description=models.TextField()
    stock=models.IntegerField()
    images=models.TextField()
    product_sizes=models.TextField()
    rating=models.IntegerField()
    is_active=models.BooleanField()
    is_paid=models.BooleanField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    is_deleted=models.BooleanField()
    def __str__(self):
        return self.product_name



