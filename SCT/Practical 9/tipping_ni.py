import pandas as pd
from difflib import get_close_matches

# Step 1: Create a list of restaurants with ratings
restaurants = {
    "Spice Kokan": {"Food": 3, "Service": 2},
    "Crispy Bite": {"Food": 7, "Service": 6},
    "Maharaja": {"Food": 9, "Service": 8},
    "Chaina Town": {"Food": 8, "Service": 7},
    "Limelight": {"Food": 9, "Service": 9},
    "Tal Kokan": {"Food": 8, "Service": 6},
    "Cake & Bake ": {"Food": 7, "Service": 8}
}

# Step 2: Suggest restaurants
print("Here are some restaurants you can try:")
for name in restaurants.keys():
    print("-", name)

# Step 3: Take input with auto-correction
user_choice = input("\nWhich restaurant would you like to go to? ").strip()
matches = get_close_matches(user_choice, restaurants.keys(), n=1, cutoff=0.6)

if matches:
    chosen_restaurant = matches[0]
    print(f"Did you mean '{chosen_restaurant}'? Using this restaurant.")
    
    # Step 4: Ask user how they rate the service
    service_rating = float(input(f"How would you rate the service at {chosen_restaurant} out of 10? "))
    
    # Step 5: Calculate tipping using a simple formula
    # Tip % = 10 + 0.5*(Food rating) + 0.5*(User service rating)
    food_rating = restaurants[chosen_restaurant]["Food"]
    tip_percent = 10 + 0.5 * food_rating + 0.5 * service_rating
    tip_percent = round(tip_percent, 2)
    
    print(f"\nBased on your rating, a suggested tip for {chosen_restaurant} is {tip_percent}% of your bill.")
else:
    print("Sorry, we could not find a restaurant matching your input.")

# Step 6: Generate large CSV with calculated tips
data = []
for name, ratings in restaurants.items():
    # Simulate some service ratings from multiple users
    for user_service in range(5, 11):  # ratings 5 to 10
        tip = 10 + 0.5 * ratings["Food"] + 0.5 * user_service
        data.append([name, ratings["Food"], user_service, round(tip, 2)])

df = pd.DataFrame(data, columns=["Restaurant", "Food_Rating", "Service_Rating", "Suggested_Tip"])
df.to_csv("restaurant_tips.csv", index=False)
#print("\nA CSV file 'restaurant_tips.csv' has been created with all restaurants and calculated tips.")
