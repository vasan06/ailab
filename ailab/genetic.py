import random

TARGET = "HELLO WORLD"
POPULATION_SIZE = 200
MUTATION_RATE = 0.01
GENERATIONS = 1000

GENES = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!., "


def random_string(length):
    return ''.join(random.choice(GENES) for _ in range(length))


def fitness(individual):
    return sum(1 for expected, actual in zip(TARGET, individual) if expected == actual)


# Initialize population
population = [random_string(len(TARGET)) for _ in range(POPULATION_SIZE)]

for generation in range(GENERATIONS):
    # Sort by fitness
    population = sorted(population, key=lambda x: fitness(x), reverse=True)

    # Check if solution found
    if fitness(population[0]) == len(TARGET):
        print(f"Generation {generation} -> {population[0]}")
        print("Target matched!")
        break

    # Select parents (top 50%)
    parents = population[:POPULATION_SIZE // 2]
    children = []

    # Crossover + Mutation
    while len(children) < POPULATION_SIZE:
        parent1, parent2 = random.sample(parents, 2)
        crossover_point = random.randint(0, len(TARGET) - 1)

        child = parent1[:crossover_point] + parent2[crossover_point:]

        # Mutation
        child = ''.join(
            c if random.random() > MUTATION_RATE else random.choice(GENES)
            for c in child
        )
        children.append(child)

    population = children

    print(f"Generation {generation} -> {population[0]} (Fitness: {fitness(population[0])})")
