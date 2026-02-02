from django.shortcuts import render, redirect

def admin_only(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_staff:
            return view_func(request, *args, **kwargs)
        return redirect('product_list')
    return wrapper