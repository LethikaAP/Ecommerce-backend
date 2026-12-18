from django.urls import path
from.import views
urlpatterns = [
    path('payments/',views.payments,name='payments'),
path('update_payment/<int:id>/', views.update_payment, name='update_payment'),
    path('delete_payment/<int:id>/', views.delete_payment, name='delete_payment')

]