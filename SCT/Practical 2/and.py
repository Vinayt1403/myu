'''It checks whether both course names entered by the user exist in a
course database and then applies AND logic to give the final result.'''
import csv
import os
filename = "courses.csv"
if not os.path.exists(filename):
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["course_name"])
        writer.writerow(["DBMS"])
        writer.writerow(["Python"])
        writer.writerow(["SQL"])
        writer.writerow(["NoSql"])
        writer.writerow(["AI"])
        writer.writerow(["DBMS"])

def and_neuron(x1, x2):
    return 1 if (x1 == 1 and x2 == 1) else 0


word1 = input("Enter first course name: ").strip().lower()
word2 = input("Enter second course name: ").strip().lower()
courses = []


with open(filename, mode="r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        courses.append(row["course_name"].strip().lower())
x1 = 1 if word1 in courses else 0
x2 = 1 if word2 in courses else 0
print(f"\nSearching in database '{filename}'...")
print(f"Is '{word1}' found? {'Yes' if x1 else 'No'}")
print(f"Is '{word2}' found? {'Yes' if x2 else 'No'}")

w1, w2 = 1, 1
theta = 2 
sum_value = w1*x1 + w2*x2
print(f"\nStep-by-step calculation :")
print(f"w1*x1 + w2*x2 = ({w1}*{x1}) + ({w2}*{x2}) = {sum_value}")
print(f"Threshold (θ) = {theta}")

# AND output using threshold
y = 1 if sum_value >= theta else 0
if y == 1:
    print("\n AND condition satisfied → Output = 1")
else:
    print("\n AND condition not satisfied → Output = 0")
print("\nFinal Output:", y)


