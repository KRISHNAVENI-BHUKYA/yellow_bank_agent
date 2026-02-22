import json
from projection import project_loan_accounts, project_loan_details

with open("mock_db.json") as f:
    db = json.load(f)


def get_user(phone, dob):
    for user in db["users"]:
        if user["phone"] == phone and user["dob"] == dob:
            return user
    return None


def get_loan_accounts(phone, dob):
    user = get_user(phone, dob)

    if not user:
        return None

    return project_loan_accounts(user["loan_accounts"])


def get_loan_details(phone, dob, account_id):

    user = get_user(phone, dob)

    for acc in user["loan_accounts"]:
        if acc["account_id"] == account_id:
            return project_loan_details(acc)

    return None