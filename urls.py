# security/urls.py
from django.urls import path
from .views import RotateSecretAPIView

urlpatterns = [
    path("rotate-secret/", RotateSecretAPIView.as_view()),
]
