import pandas as pd

a = int(input("Enter minimum visitors [threshold (a)]: "))
b = int(input("Enter maximum visitors [threshold (b)]: "))

def popularity_membership(x, a, b):
    if x <= a:
        return 0.0
    elif x >= b:
        return 1.0
    else:
        return (x - a) / (b - a)

df = pd.read_csv("sindhudurg.csv", encoding="utf-8-sig")
df.columns = df.columns.str.strip()

print("\nAvailable Tourist Places:")
for i, place in enumerate(df["Place"], start=1):
    print(f"{i}. {place}")

choice = int(input("\nSelect place number: ")) - 1
selected_place = df.loc[choice, "Place"]

visitors = int(input(f"Enter visitors per day for {selected_place}: "))

mu = popularity_membership(visitors, a, b)

# Popularity ratio in percentage
ratio = mu * 100

if mu == 0:
    status = "Not Popular"
elif mu < 0.4:
    status = "Low Popularity"
elif mu < 0.7:
    status = "Moderately Popular"
else:
    status = "Highly Popular"

print("\n====== FUZZY LOGIC RESULT ======")
print(f"Place Name        : {selected_place}")
print(f"Visitors per Day  : {visitors}")
print(f"μ(popularity)     : {mu:.2f}")
print(f"Popularity Ratio  : {ratio:.2f}%")
print(f"Fuzzy Decision    : {status}")
