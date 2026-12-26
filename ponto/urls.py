from django.urls import path

from . import views

app_name = 'ponto'

urlpatterns = [
    path('', views.home, name='home'),
    path('thanks/', views.thanks, name='thanks'),
]
