from rest_framework import serializers
from django.contrib.auth.models import User
from .models import   Inventory, Order,  Product


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)
    password2 = serializers.CharField(write_only=True, required=True)


    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']
        extra_kwargs = {
            'password': {'write_only': True}
        }
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Invalid didn't match"})
        return attrs
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        return user
    

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ['id', 'date_created']



class SaleSerializer(serializers.ModelSerializer):
    day = serializers.DateField(required=False)
    week = serializers.DateField(required=False)
    month = serializers.DateField(required=False)
    total = serializers.DecimalField(max_digits=10, decimal_places=2)


class OrderStatusSerializer(serializers.ModelSerializer):
    # status = serializers.CharField()
    # count = serializers.IntegerField()
    class Meta:
        model = Order
        fields = ['id', 'user', 'status', 'updated_at']


class top_productsSerializer(serializers.ModelSerializer):
    name = serializers.CharField()
    total_sold = serializers.IntegerField()


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = [ 'product', 'order_at']
        read_only_fields = ['id']



class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = ['id', 'name', 'description', 'price', 'stock', 'low_stock_threshold', 'time_uploaded']