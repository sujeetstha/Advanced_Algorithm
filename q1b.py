import math
import random
import matplotlib.pyplot as plt


# Utility Functions 

def euclidean_distance(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def total_tour_distance(tour, cities):
    distance = 0.0
    for i in range(len(tour)):
        distance += euclidean_distance(
            cities[tour[i]],
            cities[tour[(i + 1) % len(tour)]
        ])
    return distance


# Neighborhood Operations 

def swap_cities(tour):
    i, j = random.sample(range(len(tour)), 2)
    new_tour = tour[:]
    new_tour[i], new_tour[j] = new_tour[j], new_tour[i]
    return new_tour


def two_opt(tour):
    i, j = sorted(random.sample(range(len(tour)), 2))
    new_tour = tour[:i] + tour[i:j][::-1] + tour[j:]
    return new_tour


# Simulated Annealing

def simulated_annealing(
    cities,
    initial_temp,
    max_iter,
    cooling_type="exponential",
    alpha=0.995,
    beta=0.1
):
    n = len(cities)
    current_tour = list(range(n))
    random.shuffle(current_tour)

    current_cost = total_tour_distance(current_tour, cities)
    best_tour = current_tour[:]
    best_cost = current_cost

    temperature = initial_temp

    for _ in range(max_iter):

        if temperature <= 1e-6:
            break

        if random.random() < 0.5:
            new_tour = swap_cities(current_tour)
        else:
            new_tour = two_opt(current_tour)

        new_cost = total_tour_distance(new_tour, cities)
        delta = new_cost - current_cost

        if delta < 0 or random.random() < math.exp(-delta / temperature):
            current_tour = new_tour
            current_cost = new_cost

            if current_cost < best_cost:
                best_tour = current_tour[:]
                best_cost = current_cost

        if cooling_type == "exponential":
            temperature *= alpha
        elif cooling_type == "linear":
            temperature -= beta

    return best_tour, best_cost


# Plot Function

def plot_tour(cities, tour, title):
    x = [cities[i][0] for i in tour] + [cities[tour[0]][0]]
    y = [cities[i][1] for i in tour] + [cities[tour[0]][1]]

    plt.figure(figsize=(8, 6))
    plt.plot(x, y, marker="o")
    plt.title(title)
    plt.xlabel("X coordinate")
    plt.ylabel("Y coordinate")
    plt.grid(True)
    plt.show()


#  Main Program

def main():
    N = int(input("Enter number of cities (20–50 recommended): "))
    cities = [
        (random.uniform(0, 1000), random.uniform(0, 1000))
        for _ in range(N)
    ]

    print("\nRunning Simulated Annealing (Exponential Cooling)...")
    tour_exp, cost_exp = simulated_annealing(
        cities,
        initial_temp=1000,
        max_iter=5000,
        cooling_type="exponential"
    )
    print("Best distance (Exponential):", round(cost_exp, 2))

    print("\nRunning Simulated Annealing (Linear Cooling)...")
    tour_lin, cost_lin = simulated_annealing(
        cities,
        initial_temp=1000,
        max_iter=5000,
        cooling_type="linear"
    )
    print("Best distance (Linear):", round(cost_lin, 2))

    plot_tour(
        cities,
        tour_exp,
        "TSP Solution using Simulated Annealing (Exponential Cooling)"
    )


if __name__ == "__main__":
    main()
