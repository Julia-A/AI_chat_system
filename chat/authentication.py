from functools import wraps
from rest_framework.response import Response
from .models import User

def token_required(func):
    """
    Decorator to check if 'auth_token' is valid in request headers.
    Adds 'user' to request if token is valid.
    """
    @wraps(func)
    def wrapper(request, *args, **kwargs):
        token = request.headers.get('Authorization')  # Expect: Authorization: <token>
        if not token:
            return Response({"error": "Authentication token required"}, status=401)

        try:
            user = User.objects.get(auth_token=token)
        except User.DoesNotExist:
            return Response({"error": "Invalid authentication token"}, status=401)

        request.user = user  # Attach user to request for use in view/serializer
        return func(request, *args, **kwargs)
    return wrapper
