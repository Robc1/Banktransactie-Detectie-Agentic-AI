#analysis.py
import pandas as pd
import re

def load_file(path="./data/transactions.csv"):
    
    return pd.read_csv(path)


def rule_based_detection (file):
    flagged = []
    
    for _, row in file.iterrows():
        reasons = []
        if abs(row["amount"]) > 5000:
            reasons.append("High amount")
        if  (re.search(r'crypto|luxury', row["description"].lower())):
            reasons.append("Suspicious keyword")
        if reasons:
            flagged.append((row["transaction_id"], reasons))
    return flagged

    
