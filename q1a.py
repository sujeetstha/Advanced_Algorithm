import math
import matplotlib.pyplot as plt


def geometric_median(points, eps=1e-6, max_iter=1000):
    if not points:
        return 0.0, [0.0, 0.0]

    # Initial guess: centroid
    hub_x = sum(x for x, _ in points) / len(points)
    hub_y = sum(y for _, y in points) / len(points)

    for _ in range(max_iter):
        num_x = num_y = denom = 0.0

        for px, py in points:
            dist = math.hypot(px - hub_x, py - hub_y)
            if dist < eps:
                dist = eps

            weight = 1 / dist
            num_x += px * weight
            num_y += py * weight
            denom += weight

        new_x = num_x / denom
        new_y = num_y / denom

        if math.hypot(new_x - hub_x, new_y - hub_y) < eps:
            hub_x, hub_y = new_x, new_y
            break

        hub_x, hub_y = new_x, new_y

    total_distance = sum(
        math.hypot(px - hub_x, py - hub_y) for px, py in points
    )

    return total_distance, [hub_x, hub_y]


def read_points():
    points = []
    count = int(input("How many locations? "))

    for i in range(count):
        while True:
            raw = input(f"Point {i + 1} (x y): ").strip().split()
            if len(raw) != 2:
                print("Enter two numbers separated by space.")
                continue
            try:
                x, y = map(float, raw)
                points.append((x, y))
                break
            except ValueError:
                print("Numbers only.")
    return points


def plot_points(points, hub):
    plt.figure(figsize=(8, 6))

    x_coords = [p[0] for p in points]
    y_coords = [p[1] for p in points]

    plt.scatter(x_coords, y_coords, s=100, label="Points")
    plt.scatter(hub[0], hub[1], marker="*", s=200, label="Hub")

    for x, y in points:
        plt.plot([hub[0], x], [hub[1], y], linestyle="--")

    plt.title("Geometric Median (Optimal Hub Location)")
    plt.xlabel("X coordinate")
    plt.ylabel("Y coordinate")
    plt.grid(True)
    plt.legend()
    plt.show()


def main():
    print("=== Geometric Median Calculator ===")

    try:
        points = read_points()
        total_dist, hub = geometric_median(points)

        print("\nResult")
        print("-" * 20)
        print(f"Hub location : ({hub[0]:.5f}, {hub[1]:.5f})")
        print(f"Total distance: {total_dist:.5f}")

        choice = input(
            "\nShow plot of points and hub? (Y/N): "
        ).strip().lower()

        if choice in ("Y", "y"):
            plot_points(points, hub)

    except ValueError:
        print("Invalid input.")


if __name__ == "__main__":
    main()
