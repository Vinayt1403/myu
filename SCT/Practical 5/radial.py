import numpy as np

# Input and target values
x = np.array([0, 1, 2])
y = np.array([0, 1, 4])

# RBF parameters
centers = np.array([0, 1, 2])
sigma = 1.0

# Gaussian RBF function
def rbf(x, c, sigma):
    return np.exp(-((x - c) ** 2) / (2 * sigma ** 2))

# Compute RBF outputs
rbf_output = np.zeros((len(x), len(centers)))

for i in range(len(x)):
    for j in range(len(centers)):
        rbf_output[i][j] = rbf(x[i], centers[j], sigma)

print("RBF Output Matrix:")
print(rbf_output)

# Simple weights (assumed)
weights = np.array([0.5, 1.0, 0.5])

# Final output
final_output = rbf_output.dot(weights)

print("\nFinal Output:")
print(final_output)

print("\nTarget Output:")
print(y)
