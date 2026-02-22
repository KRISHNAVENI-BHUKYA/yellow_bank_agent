csat_store = []

def save_csat(rating, feedback):

    csat_store.append({
        "rating": rating,
        "feedback": feedback
    })

    return {"message": "Thank you for your feedback"}