from django.urls import path
from .views import feedbeck_list


urlpatterns = [
    path('',feedbeck_list,name='feedbeck_list'),
]