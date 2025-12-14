# security/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import SecretKey

class RotateSecretAPIView(APIView):
    def post(self, request):
        key = SecretKey.objects.first()
        key.rotate()
        return Response({"message": "Secret rotated successfully"})
