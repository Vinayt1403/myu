import pandas as pd
import numpy as np
import difflib
import math

# ---------------- LOAD CSV ----------------
FILE = "sindhudurg_places.csv"
df = pd.read_csv(FILE)

# ---------------- FEATURE EXTRACTION ----------------
X = []
Y = []

for _, row in df.iterrows():
    name = str(row["name"]).lower()
    location = str(row["location"]).lower()

    x1 = len(name) / 20
    x2 = difflib.SequenceMatcher(None, name, location).ratio()

    X.append([x1, x2])
    Y.append(1 if x2 >= 0.6 else 0)

X = np.array(X)
Y = np.array(Y)

# ---------------- INITIALIZE WEIGHTS ----------------
w1 = np.random.rand()
w2 = np.random.rand()
b = np.random.rand()

learning_rate = 0.1
epochs = 1200

# ---------------- SIGMOID FUNCTION ----------------
def sigmoid(a):
    return 1 / (1 + math.exp(-a))

# ---------------- DERIVATIVE OF SIGMOID ----------------
def sigmoid_derivative(y):
    return y * (1 - y)

# ---------------- INITIAL TRAINING ----------------
for _ in range(epochs):
    for i in range(len(X)):
        x1_i, x2_i = X[i]
        target = Y[i]

        # Forward pass
        a = (w1 * x1_i) + (w2 * x2_i) + b
        y = sigmoid(a)

        # Error calculation
        error = target - y
        delta = error * sigmoid_derivative(y)  # δj = Error * derivative of output

        # Weight updates Δw = η * δj * Oi
        w1 += learning_rate * delta * x1_i
        w2 += learning_rate * delta * x2_i
        b  += learning_rate * delta

# ---------------- FUNCTION: SEARCH PLACE ----------------
def search_place(user_input):
    user_input = user_input.lower()
    best_match = None
    best_score = -1

    for _, row in df.iterrows():
        place_name = str(row["name"]).lower()
        place_location = str(row["location"]).lower()

        x1 = len(place_name) / 20
        x2 = difflib.SequenceMatcher(None, user_input, place_name).ratio()

        # Boost exact substring matches
        if user_input in place_name:
            x2 += 0.2
        x2 = min(x2, 1.0)

        a = (w1 * x1) + (w2 * x2) + b
        y = sigmoid(a)

        if y > best_score:
            best_score = y
            best_match = row

    return best_match, best_score

# ---------------- USER LOOP WITH ONLINE LEARNING ----------------
while True:
    query = input("\nEnter place name (or type exit): ")
    if query.lower() == "exit":
        break

    target_place = input("Enter the tourist spot in that place: ").lower()

    # Compute features for user input
    x1_user = len(target_place) / 20
    x2_user = difflib.SequenceMatcher(None, query.lower(), target_place).ratio()

    # Forward pass
    a = (w1 * x1_user) + (w2 * x2_user) + b
    y = sigmoid(a)

    # Error calculation
    threshold = 0.6
    target_label = 1 if x2_user >= threshold else 0
    error = target_label - y
    delta = error * sigmoid_derivative(y)

    print(f"\nError: {round(error, 3)}")
    #print(f"Initial Confidence: {round(y, 3)}")

    if target_label == 0:  # mismatch detected
        # Backpropagation / online learning
        w1 += learning_rate * delta * x1_user
        w2 += learning_rate * delta * x2_user
        b  += learning_rate * delta

        # Updated output after backprop
        a_updated = (w1 * x1_user) + (w2 * x2_user) + b
        y_updated = sigmoid(a_updated)
        #print(f"Updated Confidence: {round(y_updated, 3)}")

    # Search for best match using updated weights
    best_match, best_score = search_place(target_place)
    print("\nBest Match Found")
    print("Name     :", best_match["name"])
    print("Location :", best_match["location"])
    print("Confidence:", round(best_score, 3))
