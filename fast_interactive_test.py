# fast_interactive_test.py
import requests
import json

url = "http://127.0.0.1:5000/predict"

print("💳 Credit Card Fraud Detection Quick Test")
print("Enter transaction details. Press Enter to use default values.\n")

# Default values for V1–V28 and model
default_values = {
    "V1": -1.35, "V2": -0.07, "V3": 2.53, "V4": 1.37,
    "V5": -0.33, "V6": 0.46, "V7": 0.23, "V8": 0.09,
    "V9": 0.36, "V10": 0.09, "V11": -0.55, "V12": -0.61,
    "V13": -0.99, "V14": -0.31, "V15": 1.46, "V16": -0.47,
    "V17": 0.20, "V18": 0.02, "V19": 0.40, "V20": 0.25,
    "V21": -0.01, "V22": 0.27, "V23": -0.11, "V24": 0.06,
    "V25": 0.12, "V26": -0.18, "V27": 0.13, "V28": -0.02,
    "model": "rf"
}

# Ask user for Time and Amount
time_input = input("Time (seconds) [5000]: ")
amount_input = input("Amount [$] [149.62]: ")

data = {}
data["Time"] = float(time_input) if time_input.strip() != "" else 5000
data["Amount"] = float(amount_input) if amount_input.strip() != "" else 149.62

# Add default values for V1–V28 and model
for key, value in default_values.items():
    if key not in data:
        data[key] = value

# Ensure the JSON keys are in the exact order used during training
feature_order = [
    'Time','V1','V2','V3','V4','V5','V6','V7','V8','V9','V10','V11','V12','V13','V14','V15','V16','V17',
    'V18','V19','V20','V21','V22','V23','V24','V25','V26','V27','V28','Amount'
]

data_ordered = {key: data[key] for key in feature_order}
# Include model choice separately
data_ordered["model"] = data["model"]

# Send POST request
try:
    response = requests.post(url, json=data_ordered)
    result = response.json()
    print("\n🔍 Prediction Result:")
    print(json.dumps(result, indent=4))
except Exception as e:
    print("❌ Error:", e)
