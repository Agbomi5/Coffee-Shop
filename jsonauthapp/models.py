from django.db import models
from django.contrib.auth.models import User 


# Create your models here.


class Product(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    date_created = models.DateTimeField(auto_now_add=True)
    #stock = models.PositiveIntegerField()

    def __str__(self):
        return self.name



#this is for getting all the orders in the system
class Order(models.Model):
    user = models.ForeignKey(User,  on_delete=models.CASCADE)
    product = models.ForeignKey(Product,  on_delete=models.CASCADE, related_name='product')
    #total_amount = models.DecimalField(max_digits=15, decimal_places=2)
    status = models.CharField(max_length=30, default='pending')
    order_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta: 
        ordering = ['-order_at']


    def __str__(self):
        return f'Order {self.id} by {self.user.username}'



#for getting the total sale fr daily,weekly,monthly, 
class Sale(models.Model):
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    description = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Sale(id={self.id}, amount={self.amount}, created_at={self.created_at})"
    


#the order status 
class OrderStatus(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    status = models.CharField(max_length=20, choices=STATUS_CHOICES )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - {self.status}"
    


#this is to get the top selling product
class top_products(models.Model):
    name = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
        return self.name



class Inventory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    low_stock_threshold = models.PositiveIntegerField(default=6)
    time_uploaded = models.DateTimeField(auto_now_add=True)

    def is_low_stock(self):
        return self.stock <= self.low_stock_threshold

    def __str__(self):
        return self.name   