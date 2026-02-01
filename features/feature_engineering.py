def add_features(df):
    df["is_night_txn"] = df["transaction_hour"].apply(lambda x: 1 if x < 6 else 0)
    df["foreign_transaction"] = (df["country"] != "US").astype(int)
    return df