import matplotlib.pyplot as plt
import numpy as np

# Dynamic Programming Solution 

def max_points(tile_multipliers):
    """
    Computes the maximum points obtainable by shattering tiles optimally.
    Args:
        tile_multipliers (list[int]): List of tile score multipliers.
    Returns:
        int: Maximum total points.
    """
    n = len(tile_multipliers)
    # Add virtual tiles at both ends with multiplier 1 (for out-of-bounds)
    tiles = [1] + tile_multipliers + [1]

    # dp[i][j] = max points obtainable for tiles[i..j] (exclusive)
    dp = [[0] * (n + 2) for _ in range(n + 2)]

    # Compute DP for increasing subarray lengths
    for length in range(1, n + 1):
        for left in range(1, n - length + 2):  # start index
            right = left + length - 1           # end index
            # Consider each tile as the last to shatter in subarray
            for k in range(left, right + 1):
                points = tiles[left - 1] * tiles[k] * tiles[right + 1]
                points += dp[left][k - 1] + dp[k + 1][right]
                dp[left][right] = max(dp[left][right], points)

    return dp[1][n], dp  # Return max points and DP table for visualization


#  Plot DP Table Function 

def plot_dp_table(dp):
   
    dp_array = np.array(dp)
    plt.figure(figsize=(8, 6))
    plt.imshow(dp_array, cmap='viridis', origin='upper')
    plt.colorbar(label="Max Points")
    plt.title("DP Table for Strategic Tile Shatter")
    plt.xlabel("Right Index")
    plt.ylabel("Left Index")
    plt.show()


# Main Program 

def main():
    print("=== Strategic Tile Shatter Game ===")
    
    # Example 1
    tile_multipliers = [3, 1, 5, 8]
    print("\nTest Case 1:", tile_multipliers)
    max_pts, dp_table = max_points(tile_multipliers)
    print("Maximum Points:", max_pts)
    plot_dp_table(dp_table)
    
    # Example 2
    tile_multipliers = [1, 5]
    print("\nTest Case 2:", tile_multipliers)
    max_pts, dp_table = max_points(tile_multipliers)
    print("Maximum Points:", max_pts)
    plot_dp_table(dp_table)

    # Custom Input
    custom_input = input("\nEnter your own tile multipliers separated by space: ").strip()
    if custom_input:
        try:
            tiles = list(map(int, custom_input.split()))
            max_pts, dp_table = max_points(tiles)
            print("Maximum Points:", max_pts)
            plot_dp_table(dp_table)
        except ValueError:
            print("Invalid input. Enter integers separated by spaces.")


if __name__ == "__main__":
    main()
