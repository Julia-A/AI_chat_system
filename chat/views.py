from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import UserRegistrationSerializer
from .serializers import UserLoginSerializer
from .serializers import ChatSerializer
from .authentication import token_required



# Create your views here.
# TASK 1
@api_view(['POST'])
def register(request):
    """
    User registration endpoint using serializer validation.
    Expects JSON: {"username": "your_username", "password": "your_password"}
    """
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()  # Creates the user
        return Response({"message": "User registered successfully"})
    else:
        # Return any validation errors
        return Response(serializer.errors, status=400)
    



# TASK 2
@api_view(['POST'])
def login(request):
    """
    User login endpoint using serializer.
    """
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        # All logic is handled in serializer
        return Response({
            "message": "Login successful",
            "auth_token": serializer.validated_data['auth_token']
        })
    return Response(serializer.errors, status=400)




# TASK 3
@api_view(['POST'])
@token_required
def chat(request):
    """
    Chat endpoint for sending messages to AI.
    Expects:
        Headers: Authorization: <auth_token>
        Body: {"message": "Hello AI"}
    Deducts 100 tokens per message.
    """
    serializer = ChatSerializer(data=request.data, context={'user': request.user})
    if serializer.is_valid():
        chat_instance = serializer.save()
        return Response({
            "message": chat_instance.message,
            "response": chat_instance.response,
            "remaining_tokens": request.user.tokens
        })
    return Response(serializer.errors, status=400)


# TASK 4
@api_view(['GET'])
@token_required
def token_balance(request):
    """
    Endpoint to get the user's remaining token balance.
    Requires:
        Headers: Authorization: <auth_token>
    """
    return Response({
        "username": request.user.username,
        "remaining_tokens": request.user.tokens
    })