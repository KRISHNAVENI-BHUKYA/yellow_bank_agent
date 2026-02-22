from otp_service import generate_otp, verify_otp
from loan_service import get_loan_accounts, get_loan_details

class YellowBankAgent:

    def __init__(self):
        self.state = {}
        self.authenticated = False


    def collect_user_details(self, phone, dob):

        self.state["phone"] = phone
        self.state["dob"] = dob

        otp = generate_otp(phone)

        return {
            "message": f"OTP sent successfully. (Demo OTP: {otp})"
        }


    def verify_user_otp(self, otp):

        phone = self.state["phone"]

        if verify_otp(phone, otp):

            self.authenticated = True

            return {
                "message": "Authentication successful"
            }

        return {
            "message": "Invalid OTP"
        }


    def fetch_loan_accounts(self):

        phone = self.state["phone"]
        dob = self.state["dob"]

        accounts = get_loan_accounts(phone, dob)

        return accounts


    def fetch_loan_details(self, account_id):

        phone = self.state["phone"]
        dob = self.state["dob"]

        return get_loan_details(phone, dob, account_id)