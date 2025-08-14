from django.db import models

# Create your models here.
class User(models.Model):
    # Unique username
    username = models.CharField(max_length=50, unique=True)
    # Password stored hashed (not a plain text)
    password = models.CharField(max_length=128)
    # Default 4000 tokens for every new user
    tokens = models.IntegerField(default=4000)
    #Random authentication token for login
    auth_token = models.CharField(max_length=64, blank=True, null=True)

    def __str__(self):
        return self.username
    
class Chat(models.Model):
    # Link each chat to a user
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    # User message
    message = models.TextField()
    # AI response
    response = models.TextField()
    # Timestamp of chat creation
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Chat by {self.user.username} at {self.timestamp}"