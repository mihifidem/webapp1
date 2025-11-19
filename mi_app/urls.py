from django.urls import path
from .views import inicio,api_basica

urlpatterns = [
    path('', inicio, name='inicio'),
    path('api/', api_basica, name='api'),
]
