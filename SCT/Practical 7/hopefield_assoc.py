import numpy as np

# Define patterns to store (3x3 patterns flattened to 1D)
# Using +1 for "on" and -1 for "off"
pattern1 = np.array([1, -1, 1, -1, 1, -1, 1, -1, 1])  # Checkerboard
pattern2 = np.array([-1, 1, -1, 1, -1, 1, -1, 1, -1])  # Inverse

patterns = [pattern1, pattern2]
num_neurons = len(pattern1)

# Initialize weight matrix (Hebb rule)
W = np.zeros((num_neurons, num_neurons))
for p in patterns:
    W += np.outer(p, p)  # Outer product
np.fill_diagonal(W, 0)  # No self-connection

print("Weight matrix W:")
print(W)

# Create a noisy input by flipping 2 bits in pattern1
noisy_input = pattern1.copy()
noisy_input[1] *= -1
noisy_input[7] *= -1
print("\nNoisy input:")
print(noisy_input)

# Function to update neurons synchronously
def hopfield_update(state, W):
    new_state = np.sign(W @ state)
    new_state[new_state == 0] = 1  # Treat 0 as +1
    return new_state

# Run network for a few steps
state = noisy_input
print("\nNetwork dynamics:")
for step in range(3):
    state = hopfield_update(state, W)
    print(f"Step {step+1}: {state}")

# Check if the network recalls the original pattern
print("\nOriginal pattern:", pattern1)
print("Final state after dynamics:", state)
