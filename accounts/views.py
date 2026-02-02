from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import RegistrationForm
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.http import HttpResponse
from .tokens import email_verification_token

# Create your views here.

def register_view(request):
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            send_mail(
                'Verify your email',
                'Please click the link to verify your email.',
                'admin@site.com',
                [user.email],
            )
            return redirect('login')
        return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
        return redirect('product_list')
    return render(request, 'accounts/login.html')
    
def logout_view(request):
    logout(request)
    return redirect('login')

# Verify Logic
def verify_email(request, uidb64, token):
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(pk=uid)
    except:
        user = None
    
    if user and email_verification_token.check_token(user, token):
        user.profile.is_email_verified = True
        user.profile.save()
        return render(request, 'accounts/verify_email.html')
    
    return HttpResponse('Verification failed')

def password_reset_request(request):
    if request.method == 'POST':
        email = request.POST['email']
        user  = User.objects.filter(email=email).first()
        if user:
            uid = urlsafe_base64_decode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)

            link = f"http://127.0.0.1:8000/accounts/password-reset-confirm/{uid}/{token}/"

            send_mail(
                'Password Reset',
                f'Click the link to reset your password: {link}',
                'admin@site.com',
                [email]
            )
        return render(request, 'accounts/password_reset.html')
    

def password_reset_confirm(request, uidb64, token):
    uid = urlsafe_base64_decode(uidb64).decode()
    user = User.objects.get(pk=uid)
    
    if request.method == 'POST':
        new_password = request.POST['password']
        user.set_password(new_password)
        user.save()
        return redirect('login')
    
    return render(request, 'accounts/password_reset_confirm.html')
    