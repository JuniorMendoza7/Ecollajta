from django.urls import path
from app_modelo.views import vista_modelo

urlpatterns = [
    path('', vista_modelo),
]