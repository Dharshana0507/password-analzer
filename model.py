import numpy as np
import pandas as pd
import re
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
import math

# -----------------------------
# Feature Engineering
# -----------------------------
def extract_features(password):
    length = len(password)
    upper = sum(1 for c in password if c.isupper())
    lower = sum(1 for c in password if c.islower())
    digits = sum(1 for c in password if c.isdigit())
    special = sum(1 for c in password if not c.isalnum())

    entropy = length * math.log2(
        (upper > 0) * 26 + (lower > 0) * 26 +
        (digits > 0) * 10 + (special > 0) * 32 + 1
    )

    pattern_flag = int(bool(re.search(r'(123|abc|password)', password.lower())))

    return [length, upper, lower, digits, special, entropy, pattern_flag]


# -----------------------------
# Create Dummy Dataset
# -----------------------------
data = [
    ("password123", 0, 10),
    ("P@ssw0rd!", 1, 1000),
    ("Strong#Pass2025!", 2, 100000),
    ("abc123", 0, 5),
    ("XyZ@7890!", 2, 50000),
]

X = [extract_features(p[0]) for p in data]
y_class = [p[1] for p in data]
y_reg = [p[2] for p in data]

# -----------------------------
# Train Models
# -----------------------------
clf = RandomForestClassifier()
reg = RandomForestRegressor()

clf.fit(X, y_class)
reg.fit(X, y_reg)


# -----------------------------
# Prediction Function
# -----------------------------
def predict_password(password):
    features = np.array(extract_features(password)).reshape(1, -1)

    strength = clf.predict(features)[0]
    crack_time = reg.predict(features)[0]

    labels = ["Weak", "Medium", "Strong"]

    return labels[strength], round(crack_time, 2)