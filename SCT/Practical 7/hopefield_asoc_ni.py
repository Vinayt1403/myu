import pandas as pd 
import numpy as np 
 
FILE = "sindhudurg_places.csv" 
df = pd.read_csv(FILE) 
 
if "info" not in df.columns: 
    df["info"] = "Information not available." 
 
vocab = set() 
for _, row in df.iterrows(): 
    text = f"{row['location']} {row['name']} {row['category']}".lower() 
    vocab.update(text.split()) 
vocab = sorted(list(vocab)) 
index = {word: i for i, word in enumerate(vocab)} 
N = len(vocab)  # number of neurons 
 
patterns = [] 
rows = [] 
for _, row in df.iterrows(): 
    vec = np.full(N, -1) 
    text = f"{row['location']} {row['name']} {row['category']}".lower() 
    for word in text.split(): 
        vec[index[word]] = 1 
    patterns.append(vec) 
    rows.append(row) 
 
patterns = np.array(patterns) 
W = np.zeros((N, N)) 
for p in patterns: 
    W += np.outer(p, p) 
np.fill_diagonal(W, 0) 
 
def hopfield_recall(query): 
    state = np.full(N, -1) 
    for word in query.lower().split(): 
        if word in index: 
            state[index[word]] = 1 
    # One-step update (synchronous) 
    new_state = np.sign(W @ state) 
    new_state[new_state == 0] = 1 
    similarities = [np.dot(new_state, p) for p in patterns] 
    best = np.argmax(similarities) 
    return rows[best] 
def hetero_recall(query): 
    results = [] 
    for _, row in df.iterrows(): 
        text = f"{row['location']} {row['name']} {row['category']}".lower() 
        if any(word in text for word in query.lower().split()): 
            results.append(row) 
    return results 
def associative_search(user_input): 
    print("\nHetero-Associative Recall:\n") 
    hetero = hetero_recall(user_input) 
    seen = set() 
    for r in hetero: 
        key = (r['name'], r['location']) 
        if key not in seen: 
            print(f"{r['name']} ({r['location']})") 
            seen.add(key) 
    auto = hopfield_recall(user_input) 
while True: 
    user_input = input("\nSearch Sindhudurg (or type exit): ") 
    if user_input.lower() == "exit": 
        break 
    associative_search(user_input) 
