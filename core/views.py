from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.decorators import admin_only

# Create your views here.

def index(request):
    if request.user.is_authenticated:
        return redirect(request, 'product_list')
    return render(request, 'index.html')

@login_required
@admin_only
def dashboard(request):
    return render(request, 'dashboard.html')

@admin_only
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

