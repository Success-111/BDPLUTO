from django.urls import path
from . import views
from django.contrib import admin

urlpatterns = [
    path('', views.shopPage, name='shop_page'),
]