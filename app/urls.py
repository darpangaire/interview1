from django.urls import path
from .views import *

urlpatterns = [
  path('',home,name='home'),
  path('update/<int:pk>/',update_task,name='update'),
  path('delete/<int:pk>/',delete_task,name='delete'),
  
]

