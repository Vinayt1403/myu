def activate_function(x):
    if x > 0:
        return x
    else:
        return 0

fitness_factors = ["Exercise hours per week", 
                   "Daily water intake (liters)", 
                   "Sleep hours per night", 
                   "Daily steps (in 1000s)"]


weights = [0.4, 0.2,0.3 , 0.1]

bias = -2.0

#User input
inputs = []
for factor in fitness_factors:
    val = float(input(f"Enter {factor}: "))
    inputs.append(val)

#
z = 0
for i in range(len(fitness_factors)):
    z = z + (inputs[i] * weights[i])

z = z + bias

# Apply activation function
fitness_score = activate_function(z)


if fitness_score >= 4:
    fitness_status = "Fit"
else:
    fitness_status = "Unfit"


print("\n--- Fitness Results ---")
print("Fitness Score (4 Needed):", fitness_score)
print("Fitness Status:", fitness_status)
