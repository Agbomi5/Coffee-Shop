from django.urls import path, include
#from rest_framework.routers import DefaultRouter
from . import views


urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    #path('profile/', views.ProfileView.as_view(), name='profile'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('users/', views.usersProfileView.as_view(), name='usersProfile'),
    path('users/me', views.CurrentusersView.as_view(), name='usersProfile'),
    path('users/<int:id>/', views.usersView.as_view(), name='users'),
    path('menu/', views.ProductListCreateView.as_view(), name='product_list_create'),
    path('menu/<int:id>/', views.ProductDetailView.as_view(), name='product_detail'),
  #  path('menu/<int:id>/delete/', views.ProductDeleteView.as_view(), name='product_delete'),
    path('dashboard/sales', views.DashboardView.as_view(), name='dashboard'),
    path('orders/', views.PlaceOrderView.as_view(), name='PlaceOrders'),
    path('orders/<int:id>/', views.OrderStatsView.as_view(), name='OrderStats'),
   # path('orders/<int:id>/delete', views.CancelOrderView.as_view(), name='PlaceOrders'),
    path('orders', views.OrderListView.as_view(), name='Orderlist'),
    path('dashboard/orders/', views.OrderStatusView.as_view(), name='orderstats'),
    path('dashboard/top-products/', views.top_productsView.as_view(), name='top products'),
    path('orders/my/',views.PlaceOrderListView.as_view(), name='PlaceOrderList'),
    path('inventoryupdate/<int:id>/', views.UpdateStockView.as_view(), name='inventoryupdate'),
    path('inventory/', views.InventoryListView.as_view(), name='inventory'),
    path('inventory/low-stock', views.LowStockInventoryView.as_view(), name='lowStock')
]
