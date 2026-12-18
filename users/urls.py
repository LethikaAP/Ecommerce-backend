from django.urls import path
from .import views
urlpatterns = [
    path('register/',views.register_user,name='register'),
    path('login/',views.login_user,name='login'),
    path('address/',views.add_address,name='add_address'),
    path('get_address/',views.get_address,name='get_address'),
    path('update_address/<int:id>/', views.update_address, name='update_address'),
    path('delete_address/<int:id>/',views.delete_address,name='delete_address'),
    path('logout_user/<int:id>/',views.logout_user,name='logout_user')


]
