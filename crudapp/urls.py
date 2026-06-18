
from django.urls import path, include
from .import views


urlpatterns = [
    path('register/',views.register_page,name='register'),
    path('',views.login_page,name='login'),
    path('index/',views.index_employee,name='index'),
    path('create/',views.create_employee,name='create'),
    path('update/<int:id>/',views.update_employee,name='update'),
    path('delete/<int:id>/',views.delete_employee,name='delete'), 
  
]
