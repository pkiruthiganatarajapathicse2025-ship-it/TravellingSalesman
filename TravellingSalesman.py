INF = float('inf')

# Find the first minimum edge from a city
def first_min(cost, i, n):
    minimum = INF

    for k in range(n):
        if i != k and cost[i][k] < minimum:
            minimum = cost[i][k]

    return minimum


# Find the second minimum edge from a city
def second_min(cost, i, n):
    first = INF
    second = INF

    for j in range(n):
        if i == j:
            continue

        if cost[i][j] <= first:
            second = first
            first = cost[i][j]

        elif cost[i][j] < second:
            second = cost[i][j]

    return second


# Branch and Bound function
def tsp_branch_and_bound(cost, n):
    final_path = [-1] * (n + 1)
    visited = [False] * n

    final_path[0] = 0

    # Calculate initial lower bound
    bound = 0

    for i in range(n):
        bound += first_min(cost, i, n)
        bound += second_min(cost, i, n)

    # Each edge is counted twice
    bound = bound / 2

    current_path = [-1] * (n + 1)
    current_path[0] = 0
    visited[0] = True

    best_cost = [INF]

    def branch(current_bound, current_weight, level):
        # If all cities are visited
        if level == n:
            last_city = current_path[level - 1]

            # Check if there is an edge back to starting city
            if cost[last_city][0] != INF:
                total_cost = (
                    current_weight +
                    cost[last_city][0]
                )

                if total_cost < best_cost[0]:
                    best_cost[0] = total_cost

                    for i in range(n):
                        final_path[i] = current_path[i]

                    final_path[n] = 0

            return

        # Try every unvisited city
        for next_city in range(n):

            if (
                not visited[next_city]
                and cost[current_path[level - 1]][next_city] != INF
            ):

                previous_bound = current_bound

                # Calculate new bound
                if level == 1:
                    current_bound -= (
                        first_min(
                            cost,
                            current_path[level - 1],
                            n
                        )
                        + first_min(cost, next_city, n)
                    ) / 2

                else:
                    current_bound -= (
                        second_min(
                            cost,
                            current_path[level - 1],
                            n
                        )
                        + first_min(cost, next_city, n)
                    ) / 2

                current_weight += cost[
                    current_path[level - 1]
                ][next_city]

                # Branch only if it can improve the current solution
                if current_bound + current_weight < best_cost[0]:

                    current_path[level] = next_city
                    visited[next_city] = True

                    branch(
                        current_bound,
                        current_weight,
                        level + 1
                    )

                    visited[next_city] = False

                # Backtrack
                current_weight -= cost[
                    current_path[level - 1]
                ][next_city]

                current_bound = previous_bound

    branch(bound, 0, 1)

    return final_path, best_cost[0]


# ----------------------------------------------------
# 5-City TSP Cost Matrix
# ----------------------------------------------------

cost = [
    [INF, 10, 8, 9, 7],
    [10, INF, 10, 5, 6],
    [8, 10, INF, 8, 9],
    [9, 5, 8, INF, 6],
    [7, 6, 9, 6, INF]
]

n = 5

cities = ['A', 'B', 'C', 'D', 'E']


# ----------------------------------------------------
# Solve TSP using Branch and Bound
# ----------------------------------------------------

best_path, best_cost = tsp_branch_and_bound(cost, n)


# ----------------------------------------------------
# Display Cost Matrix
# ----------------------------------------------------

print("5-City TSP - Cost Matrix:")
print(f'{"":>5}', end='')

for city in cities:
    print(f'{city:>6}', end='')

print()

for i in range(n):
    print(f'{cities[i]:>5}', end='')

    for j in range(n):
        if cost[i][j] == INF:
            print(f'{"INF":>6}', end='')
        else:
            print(f'{cost[i][j]:>6}', end='')

    print()


# ----------------------------------------------------
# Display Optimal Tour
# ----------------------------------------------------

print("\nOptimal Tour:")

tour = " -> ".join(
    cities[i] for i in best_path
)

print(tour)

print(f"Minimum Cost: {best_cost}")


# ----------------------------------------------------
# Path Verification
# ----------------------------------------------------

print("\nPath Verification:")

total = 0

for i in range(n):
    u = best_path[i]
    v = best_path[i + 1]

    edge_cost = cost[u][v]
    total += edge_cost

    print(
        f"{cities[u]} -> {cities[v]}: "
        f"cost = {edge_cost}"
    )

print(f"\nTotal Cost = {total}")