#ART
import numpy as np

# Input patterns (binary)
patterns = np.array([
    [1, 0, 1, 0],
    [1, 1, 1, 0],
    [0, 0, 1, 1],
    [0, 1, 1, 1]
])

# Vigilance parameter
rho = 0.6

# List to store clusters
clusters = []

def similarity(p1, p2):
    return np.sum(p1 & p2) / np.sum(p1)

print("ART Clustering Process:\n")

for p in patterns:
    assigned = False

    for i, c in enumerate(clusters):
        sim = similarity(p, c)
        if sim >= rho:
            clusters[i] = c & p   # resonance
            print(f"Pattern {p} → Cluster {i+1}")
            assigned = True
            break

    if not assigned:
        clusters.append(p)
        print(f"Pattern {p} → New Cluster {len(clusters)}")

print("\nFinal Clusters:")
for i, c in enumerate(clusters):
    print(f"Cluster {i+1}: {c}")
