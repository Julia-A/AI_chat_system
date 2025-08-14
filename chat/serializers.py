from rest_framework import serializers
from .models import User
from .models import Chat
from django.contrib.auth.hashers import make_password
from django.contrib.auth.hashers import check_password
import re
import secrets

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)  # Hide password in responses

    class Meta:
        model = User
        fields = ['username', 'password', 'tokens']

    def validate_username(self, value):
        """Validate username rules."""
        if len(value) < 3 or len(value) > 50:
            raise serializers.ValidationError("Username must be between 3 and 50 characters")
        if not re.match(r'^\w+$', value):
            raise serializers.ValidationError("Username can only contain letters, numbers, and underscores")
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already exists")
        return value

    def validate_password(self, value):
        """Validate password complexity."""
        if len(value) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters long")
        if not re.search(r'[A-Z]', value):
            raise serializers.ValidationError("Password must contain at least one uppercase letter")
        if not re.search(r'[a-z]', value):
            raise serializers.ValidationError("Password must contain at least one lowercase letter")
        if not re.search(r'\d', value):
            raise serializers.ValidationError("Password must contain at least one number")
        return value

    def create(self, validated_data):
        """Create user with hashed password and default tokens."""
        validated_data['password'] = make_password(validated_data['password'])
        validated_data['tokens'] = 4000  # Ensure default tokens
        return super().create(validated_data)


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    auth_token = serializers.CharField(read_only=True) # Returned after Login

    def validate(self, data):
        """
        Validate username and password.
        Generate authentication token if login is successful
        """

        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            raise serializers.ValidationError("Username and password are required")
        
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid username or password")
        

        if not check_password(password, user.password):
            raise serializers.ValidationError("Invalid username or password")
        


        # Generate random token (64 chars) and save to user
        token = secrets.token_hex(32)
        user.auth_token = token
        user.save()

        # Attach user and token to serializer data
        data['user'] = user
        data['auth_token'] = token
        return data
    



class ChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chat
        fields = ['user', 'message', 'response', 'timestamp']
        read_only_fields = ['user', 'response', 'timestamp']

    def create(self, validated_data):
        """
        Deduct 100 tokens from the user and create a chat entry.
        Returns dummy AI response.
        """
        user = self.context['user']  # Pass user from view via context

        if user.tokens < 100:
            raise serializers.ValidationError("Insufficient tokens")

        # Deduct tokens
        user.tokens -= 100
        user.save()

        # Hardcoded AI response
        response_text = f"AI Response to: {validated_data['message']}"

        # Save chat entry
        chat = Chat.objects.create(
            user=user,
            message=validated_data['message'],
            response=response_text
        )

        return chat
