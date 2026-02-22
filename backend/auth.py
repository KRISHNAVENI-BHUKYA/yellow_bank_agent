from loan_service import get_user

class AuthService:

    def __init__(self):
        self.authenticated_users = {}


    def validate_user(self, phone: str, dob: str):
        """
        Check if phone and DOB match database
        """

        user = get_user(phone, dob)

        if user:
            return True

        return False


    def mark_authenticated(self, phone: str):
        """
        Mark user as authenticated after OTP verification
        """
        self.authenticated_users[phone] = True


    def is_authenticated(self, phone: str):
        """
        Check authentication status
        """

        return self.authenticated_users.get(phone, False)