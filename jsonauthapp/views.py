from datetime import datetime, timedelta
from rest_framework import generics, permissions
from .serializers import  InventorySerializer, OrderStatusSerializer, OrderSerializer, ProductSerializer, RegisterSerializer, top_productsSerializer
from django.contrib.auth.models import User
from rest_framework.views import APIView
from django.http import JsonResponse
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from django.contrib.auth import authenticate
from .models import   Inventory, Order, Product, Sale, top_products, OrderStatus
from django.db.models import Sum, Count, F
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework import status

#from jsonauth.jsonauthapp import models



# Create your views here.

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer


class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:

            refresh =  RefreshToken.for_user(user)

            return JsonResponse({
                'username': (username),

                'refresh': str(refresh),
                
                'access': str(refresh.access_token)
            }, status=status.HTTP_200_OK)
            
        else:
            return JsonResponse(
                {"detail": "invalid credentials"},
                 status=status.HTTP_401_UNAUTHORIZED
             )
            
        

# class ProfileView(APIView):
#     permission_classes = [permissions.IsAuthenticated]

#     def get(self, request):
#         serializer = RegisterSerializer(request.user)
#         return Response(serializer.data)


#this list all users in the system 
class usersProfileView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [IsAdminUser]

    def get_queryset(self):
        return User.objects.all()
    

#this gets and updates the profile of the current user 
class CurrentusersView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [IsAuthenticated]
    #lookup_field = 'id'

    def get_object(self):
        return self.request.user
    

#this update a specific user details base on their id 
class usersView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [IsAdminUser]
    lookup_field = 'id'



class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminUser]
    lookup_field = 'id'


#this this allows authenticated users to create orders or place orders
class PlaceOrderView(generics.CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        

#this provides the total amount of goods sold daily, weekly and monthly 
class DashboardView(APIView):
    def get(self, request):
        today = datetime.today()
        start_of_week = today - timedelta(days=today.weekday())
        start_of_month = today.replace(day=1)


        daily_sales = Sale.objects.filter(created_at__date=today.date()).aggregate(total=Sum('amount'))['total'] or 0
        weekly_sales = Sale.objects.filter(created_at__date__gte=start_of_week.date()).aggregate(total=Sum('amount'))['total'] or 0
        monthly_sales = Sale.objects.filter(created_at__date__gte=start_of_month.date()).aggregate(total=Sum('amount'))['total'] or 0


        return Response({
            'daily_sales': daily_sales,
            'weekly_sales': weekly_sales,
            'monthly_sales': monthly_sales
        })



#this provides the status of orders 
class OrderStatusView(APIView):
    def get(self, request):
        status_counts = OrderStatus.objects.values('status').annotate(count=Count('id'))
        return Response(OrderStatusSerializer(status_counts, many=True).data)
    

#this list the top 10 most sold products 
class top_productsView(APIView):
    def get(self, request):
        products = top_products.objects.values('name').annotate(
            total_sold = Sum('name')
        ).order_by('-total_sold')[:10]

        return Response(top_productsSerializer(products, many=True).data)
    

#this list all orders in the system
class OrderListView(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAdminUser]


#this list the order of a specific user
class PlaceOrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]


    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)
    

#this handles getting or updating a specific order status base on it id
class OrderStatsView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderStatusSerializer
    lookup_field = 'id'


class InventoryListView(generics.ListAPIView):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
    permission_classes = [IsAdminUser]


class UpdateStockView(generics.UpdateAPIView):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
    permission_classes = [IsAdminUser]
    lookup_field = 'id'


class LowStockInventoryView(generics.ListAPIView):
    serializer_class = InventorySerializer
    permission_classes = [IsAdminUser]

    def get_queryset(self):
        return Inventory.objects.filter(stock__lte=F('low_stock_threshold'))