from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import ChatHistory
from .healthcare_ai import healthcare_bot
import json

def login_view(request):
    """Handle user login"""
    if request.user.is_authenticated:
        return redirect('chatbot')

    error_message = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('chatbot')
        else:
            error_message = "Invalid username or password. Please try again."

    return render(request, 'login.html', {'error': error_message})

@login_required
def chatbot_view(request):
    """Display chatbot interface"""
    return render(request, 'chatbot.html', {
        'username': request.user.username
    })

@login_required
def logout_view(request):
    """Handle user logout"""
    logout(request)
    return redirect('login')

@login_required
@csrf_exempt
def chat_api(request):
    """API endpoint for chat messages"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '').strip()

            if not user_message:
                return JsonResponse({
                    'error': 'Message cannot be empty'
                }, status=400)

            # Generate AI response
            bot_response = healthcare_bot.generate_response(user_message)

            # Save to database
            ChatHistory.objects.create(
                user=request.user,
                message=user_message,
                response=bot_response
            )

            return JsonResponse({
                'response': bot_response,
                'timestamp': 'now'
            })

        except Exception as e:
            return JsonResponse({
                'error': f'Error processing message: {str(e)}'
            }, status=500)

    return JsonResponse({'error': 'Invalid request method'}, status=405)
