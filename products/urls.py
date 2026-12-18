from django.urls import path
from .import views
urlpatterns = [
    path('',views.products,name='products'),
    path('update_product/<int:id>/', views.update_product, name='update_product'),
path('delete_product/<int:id>/', views.delete_product, name='delete_product')
    ]