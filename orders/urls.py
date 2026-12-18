from django.urls import path
from .import views
urlpatterns = [
    path('orders/',views.orders,name='orders'),
path('update_order/<int:id>/', views.update_order, name='update_order'),
    path('delete_order/<int:id>/', views.delete_order, name='delete_order'),
path('add_order_item/', views.add_order_item, name='add_order_item'),
    path('get_order_items/', views.get_order_items, name='get_order_items'),
    path('update_order_item/<int:id>/', views.update_order_item, name='update_order_item'),
    path('delete_order_item/<int:id>/', views.delete_order_item, name='delete_order_item'),
    path('calculate_order_total/', views.calculate_order_total, name='calculate_order_total'),
    path('add_order_item/', views.add_order_item, name='add_order_item'),
path('get_order_items_by_order/<int:id>/', views.get_order_items_by_order, name='get_order_items_by_order'),
    path('cancel_order/<int:id>/', views.cancel_order, name='cancel_order'),
    path('update_order_status/<int:id>/', views.update_order_status, name='update_order_status'),
    path('get_order_by_id/<int:id>/', views.get_order_by_id, name='get_order_by_id'),
path('get_orders_by_user/<int:user_id>/', views.get_orders_by_user, name='get_orders_by_user'),
path('get_orders_by_status/<str:status>/', views.get_orders_by_status, name='get_orders_by_status')
]