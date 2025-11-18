from django.urls import path
from . import views as webpages

app_name = 'transporte'

urlpatterns = [
    path('', webpages.home, name='home'),
]