"""
URL configuration for chatbot app.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('chatbot/', views.chatbot_view, name='chatbot'),
    path('logout/', views.logout_view, name='logout'),
    path('api/chat/', views.chat_api, name='chat_api'),
]
