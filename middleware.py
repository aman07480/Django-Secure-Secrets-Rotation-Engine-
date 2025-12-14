# security/middleware.py
from django.http import JsonResponse
from .models import SecretKey
from .utils import is_secret_valid

class SecretAuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        secret = request.headers.get("X-API-SECRET")

        if not secret:
            return JsonResponse({"error": "Missing API Secret"}, status=401)

        key = SecretKey.objects.first()

        if not is_secret_valid(key, secret):
            return JsonResponse({"error": "Invalid or expired secret"}, status=403)

        return self.get_response(request)
