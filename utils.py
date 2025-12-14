# security/utils.py
from django.utils import timezone

def is_secret_valid(secret_obj, provided_secret):
    if provided_secret == secret_obj.current_secret:
        return True

    if secret_obj.previous_secret:
        expiry = secret_obj.rotated_at + timezone.timedelta(
            minutes=secret_obj.grace_minutes
        )
        if timezone.now() <= expiry:
            return provided_secret == secret_obj.previous_secret

    return False
