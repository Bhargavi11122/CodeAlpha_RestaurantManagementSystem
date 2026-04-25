from django.urls import path
from .import views

urlpatterns=[
    path('menu/',views.menu_view,name='menu_view'),
    path('orders/',views.place_order,name='place_order'),
]