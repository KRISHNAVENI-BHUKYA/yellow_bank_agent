from fastapi import FastAPI
from agent import YellowBankAgent

app = FastAPI()

agent = YellowBankAgent()


@app.post("/collect-details")
def collect(phone: str, dob: str):

    return agent.collect_user_details(phone, dob)


@app.post("/verify-otp")
def verify(otp: str):

    return agent.verify_user_otp(otp)


@app.get("/loan-accounts")
def accounts():

    return agent.fetch_loan_accounts()


@app.get("/loan-details")
def details(account_id: str):

    return agent.fetch_loan_details(account_id) 