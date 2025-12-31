# 1B. Calculate the output of neural net using both binary and bipolar sigmoidal function.

import math

# Weights, bias, and fitness factors
weights = [0.4, 0.2, 0.3, 0.1]
bias = -2.0
fitness_factors = ["Exercise hours/week","Water intake (L/day)","Sleep hours/night","Daily steps (1000s)"]

# Collect user inputs
inputs = [float(input(f"Enter {f}: ")) for f in fitness_factors]

# Weighted sum
z = sum(i*w for i,w in zip(inputs, weights)) + bias

# Activation functions
binary_sigmoid = 1 / (1 + math.exp(-z))
bipolar_sigmoid = (1 - math.exp(-z)) / (1 + math.exp(-z))

# Determine fitness status
binary_status = "Fit" if binary_sigmoid >= 0.5 else "Unfit"
bipolar_status = "Fit" if bipolar_sigmoid >= 0 else "Unfit"

# Display results
print("\n--- Fitness Results ---")
print(f"Binary Sigmoid Score: {binary_sigmoid:.3f}, Status: {binary_status}")
print(f"Bipolar Sigmoid Score: {bipolar_sigmoid:.3f}, Status: {bipolar_status}")
