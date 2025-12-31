import random

# Fitness function
def fitness(x): return x**2

# Initialize population
pop = [random.randint(0,10) for _ in range(4)]
print("Initial population:", pop)

for g in range(3):  # 3 generations
    pop.sort(key=fitness, reverse=True)
    p1, p2 = pop[0], pop[1]            # select top 2
    # Crossover: average
    c1, c2 = (p1+p2)//2, (p1+p2+1)//2
    # Mutation: ±1
    if random.random()<0.2: c1 = max(0,min(10,c1+random.choice([-1,1])))
    if random.random()<0.2: c2 = max(0,min(10,c2+random.choice([-1,1])))
    pop = [p1,p2,c1,c2]
    print(f"Gen {g+1}: {pop}")

best = max(pop,key=fitness)
print("Best number:", best, "f(x):", fitness(best))
