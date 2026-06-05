from django.urls import path
from . import views

urlpatterns = [
  
    path('', views.index_view, name='index'),
    
   
    path('api/products/', views.get_products_api, name='products_api'),
    

    path('api/order/create/', views.create_order_api, name='create_order_api'),
]