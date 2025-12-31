import random
import math
import csv

class City:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y

    def distance(self, city):
        return math.sqrt((self.x - city.x) ** 2 + (self.y - city.y) ** 2)

    def __repr__(self):
        return self.name

class Fitness:
    def __init__(self, route):
        self.route = route

    def route_distance(self):
        return sum(
            self.route[i].distance(self.route[i + 1])
            for i in range(len(self.route) - 1)
        )

def load_cities(filename):
    cities = {}
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cities[row["Place"]] = City(
                row["Place"], float(row["X"]), float(row["Y"])
            )
    return cities

def create_route(start, destination, mid_cities):
    return [start] + random.sample(mid_cities, len(mid_cities)) + [destination]


def initial_population(size, start, destination, mid_cities):
    return [create_route(start, destination, mid_cities) for _ in range(size)]

def crossover(parent1, parent2, start, destination):
    mid1 = parent1[1:-1]
    mid2 = parent2[1:-1]

    a, b = sorted(random.sample(range(len(mid1)), 2))
    child_mid = mid1[a:b]

    for city in mid2:
        if city not in child_mid:
            child_mid.append(city)

    return [start] + child_mid + [destination]


def mutate(route, rate=0.15):
    mid = route[1:-1]
    for i in range(len(mid)):
        if random.random() < rate:
            j = random.randint(0, len(mid) - 1)
            mid[i], mid[j] = mid[j], mid[i]
    return [route[0]] + mid + [route[-1]]


def genetic_algorithm(start, destination, mid_cities,
                      pop_size=60, generations=200, required_routes=5):

    population = initial_population(pop_size, start, destination, mid_cities)

    for _ in range(generations):
        new_population = []
        for _ in range(pop_size):
            p1 = random.choice(population)
            p2 = random.choice(population)
            child = crossover(p1, p2, start, destination)
            child = mutate(child)
            new_population.append(child)
        population = new_population

    # Remove duplicate routes
    unique_routes = {}
    for route in population:
        key = tuple(city.name for city in route)
        dist = Fitness(route).route_distance()
        if key not in unique_routes:
            unique_routes[key] = (route, dist)

    # Sort routes by distance
    sorted_routes = sorted(unique_routes.values(), key=lambda x: x[1])

    return sorted_routes[:required_routes]


# ---------------- MAIN PROGRAM ----------------
cities = load_cities("sindhudurg.csv")

start_city = cities["Kudal"]

# Create lookup excluding Kudal
city_lookup = {
    name.lower(): name
    for name in cities
    if name != "Kudal"
}

print("\nAvailable Destinations (from Kudal):")
for place in city_lookup.values():
    print("-", place)

destination_input = input("\nEnter destination from Kudal: ").strip().lower()

if destination_input not in city_lookup:
    print("Invalid destination! Please choose from the list above.")
    exit()

destination_name = city_lookup[destination_input]
destination_city = cities[destination_name]

mid_cities = [
    city for name, city in cities.items()
    if name not in ["Kudal", destination_name]
]

print(f"\nRoutes from Kudal to {destination_name}:\n")

routes = genetic_algorithm(start_city, destination_city, mid_cities)

for i, (route, dist) in enumerate(routes, start=1):
    print(f"Route {i}: {' -> '.join(city.name for city in route)}")
    print(f"Total Distance: {dist:.2f}\n")

best_route, best_dist = routes[0]
print("BEST & NEAREST ROUTE:")
print(" -> ".join(city.name for city in best_route))
print(f"Distance: {best_dist:.2f}")
