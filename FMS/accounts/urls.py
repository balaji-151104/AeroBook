from django.urls import path 
from .views import *

urlpatterns = [
    path('reg/',register,name='reg'),
    path('login/',login_,name='login'),
    path('logout/',logout_,name='logout'),
    path('pro/',profile,name='profile')
]