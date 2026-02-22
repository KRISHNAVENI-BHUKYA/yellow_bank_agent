def project_loan_accounts(raw_accounts):
    """
    Only send necessary fields to LLM
    """
    projected = []

    for acc in raw_accounts:
        projected.append({
            "account_id": acc["account_id"],
            "loan_type": acc["loan_type"],
            "tenure": acc["tenure"]
        })

    return projected


def project_loan_details(raw):
    return {
        "tenure": raw["tenure"],
        "interest_rate": raw["interest_rate"],
        "principal_pending": raw["principal_pending"],
        "interest_pending": raw["interest_pending"],
        "nominee": raw["nominee"]
    }