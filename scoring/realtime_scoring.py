def score_transaction(model, transaction):
    score = model.decision_function([transaction])
    return score[0]