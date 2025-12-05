from django.contrib import admin
from .models import Inventory, OrderStatus,  Product, Sale, top_products

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'description', 'image']




@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
     list_display = ['name', 'price', 'description', 'stock', 'low_stock_threshold', 'time_uploaded' ]



@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['id', 'amount', 'created_at']



@admin.register(OrderStatus)
class OrderStatusAdmin(admin.ModelAdmin):
    list_display = ['id', 'status']


@admin.register(top_products)
class TopProductsAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']



