from django.urls import path
from .views import home, base, Contact, Order

app_name = 'Business'

urlpatterns = [
    path('', home, name='home'),
    path('base/', base, name='base'),
    path('contact/', Contact, name='contact'),
    path('order/', Order, name='order'),
]
