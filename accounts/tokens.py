from django.contrib.auth.tokens import PasswordResetTokenGenerator

class EmailVerificationTokenGenerator(PasswordResetTokenGenerator):
    """
    Token generator for email verification.
    Inherits from PasswordResetTokenGenerator to leverage its secure token generation.
    """
    def _make_hash_value(self, user, timestamp):
        return f"{user.pk}{timestamp}{user.profile.is_email_verified}"
    
email_verification_token = EmailVerificationTokenGenerator()