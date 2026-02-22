import random

VALID_OTPS = ["1234", "5678", "7889", "1209"]

otp_store = {}

def generate_otp(phone):
    otp = random.choice(VALID_OTPS)
    otp_store[phone] = otp
    return otp

def verify_otp(phone, user_otp):
    return otp_store.get(phone) == user_otp