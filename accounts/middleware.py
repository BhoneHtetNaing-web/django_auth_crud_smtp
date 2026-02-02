from django.shortcuts import redirect

class VerifiedEmailMiddleware:
    """
    Middleware that checks if the user's email is verified.
    If not, it redirects them to the email verification page.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            if not hasattr(request.user, 'profile'):
                return redirect('logout')
            
            if not request.user.profile.is_email_verified:
                return redirect('logout')

        return self.get_response(request)