from pydantic import BaseModel


# Request Models

class UserDetailsRequest(BaseModel):
    phone: str
    dob: str


class OTPRequest(BaseModel):
    phone: str
    otp: str


class LoanDetailsRequest(BaseModel):
    account_id: str



# Response Models

class MessageResponse(BaseModel):
    message: str


class LoanAccount(BaseModel):
    account_id: str
    loan_type: str
    tenure: str


class LoanDetails(BaseModel):
    tenure: str
    interest_rate: str
    principal_pending: str
    interest_pending: str
    nominee: str


class CSATRequest(BaseModel):
    rating: int
    feedback: str