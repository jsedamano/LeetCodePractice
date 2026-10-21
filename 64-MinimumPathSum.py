'''
Given a m x n grid filled with non-negative numbers, find a path from top left
to bottom right, which minimizes the sum of all numbers along its path.

Note: You can only move either down or right at any point in time.

Input: grid = [[1,3,1],[1,5,1],[4,2,1]]
Output: 7
Explanation: Because the path 1 → 3 → 1 → 1 → 1 minimizes the sum.

https://leetcode.com/problems/minimum-path-sum/
'''

# First approach [Time: O(m x n), Space: O(m x n)]
def minPathSum1(grid):
    m = len(grid)       # Number of rows
    n = len(grid[0])    # Number of columns

    # Create the cost grid
    cost = [[0] * n for _ in range(m)]

    # Calculate the cost for every cell
    for i in range(m):          # i = rows (vertical)
        for j in range(n):      # j = columns (horizontal)
            # Top left cell
            if i == 0 and j == 0:
                cost[0][0] = grid[0][0]
            # First row cells
            elif i == 0:
                cost[i][j] = cost[i][j - 1] + grid[i][j]
            # First column cells
            elif j == 0:
                cost[i][j] = cost[i - 1][j] + grid[i][j]
            # Other cells
            else:
                cost[i][j] = min(cost[i - 1][j], cost[i][j - 1]) + grid[i][j]

    # Return the bottom right cell of the cost grid
    return cost[m - 1][n - 1]

# Second Approach [Time: O(m x n), Space: O(1)]
def minPathSum2(grid):
    m = len(grid)       # Number of rows
    n = len(grid[0])    # Number of columns

    # Calculate and store the cost for every cell in the original grid
    for i in range(m):          # m = rows (vertical)
        for j in range(n):      # n = columns (horizontal)
            # Top left cell
            if i == 0 and j == 0:
                continue
            # First row cells
            elif i == 0:
                grid[i][j] += grid[i][j - 1]
            # First column cells
            elif j == 0:
                grid[i][j] += grid[i - 1][j]
            # Other cells
            else:
                grid[i][j] += min(grid[i - 1][j], grid[i][j - 1])

    # Return the bottom right cell of the grid
    return grid[m - 1][n - 1]


# --------------------------------
# Tests
def test_solution():
    test_cases = [
        ([[1, 3, 1], [1, 5, 1], [4, 2, 1]], 7),
        ([[1, 2, 3], [4, 5, 6]], 12),
        ([[5]], 5),
        ([[0]], 0),
        ([[1]], 1),
        ([[1, 2, 3, 4]], 10),
        ([[1], [2], [3], [4]], 10),
        ([[0, 0, 0], [0, 0, 0]], 0),
        ([[1, 0, 3], [2, 0, 1]], 2),
        ([[1, 9], [1, 1]], 3),
        ([[1, 2], [1, 1]], 3),
        ([[1, 2], [3, 4], [5, 6]], 13),
        ([[9, 1, 1], [1, 9, 1], [1, 1, 1]], 13),
        ([[1, 100, 1], [1, 100, 1], [1, 1, 1]], 5),
        ([[1, 1, 100], [100, 1, 100], [100, 1, 1]], 5),
        ([[1, 1, 1], [100, 100, 1], [1, 1, 1]], 5),
        ([[1, 2, 5], [3, 2, 1]], 6),
        ([[1, 99, 1], [1, 1, 1]], 4),
        ([[2, 1, 3], [3, 1, 1], [4, 2, 1]], 6),
        ([[1000000, 1000000], [1000000, 1000000]], 3000000),
    ]

    functions = [minPathSum1, minPathSum2]

    for grid, expected in test_cases:
        for fn in functions:
            result = fn([row[:] for row in grid])
            assert result == expected, \
                f"❌ {fn.__name__} failed for grid={grid}: expected {expected}, got {result}"

    print("✅ All tests passed!")

test_solution()