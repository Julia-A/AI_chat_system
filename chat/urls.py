from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),  # /api/register/
    path('login/', views.login, name='login'),           # /api/login/
    path('chat/', views.chat, name='chat'),  # /api/chat/
    path('tokens/', views.token_balance, name='token_balance'),  # /api/tokens/
]
