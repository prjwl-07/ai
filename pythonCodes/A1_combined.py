
import heapq

# Step 1: Define Graph
graph = {
    'A': [('B', 6), ('F', 3)],
    'B': [('A', 6), ('C', 3), ('D', 2)],
    'C': [('B', 3), ('D', 1), ('E', 5)],
    'D': [('B', 2), ('C', 1), ('E', 8)],
    'E': [('C', 5), ('D', 8), ('J', 5), ('I', 5)],
    'F': [('A', 3), ('G', 1), ('H', 7)],
    'G': [('F', 1), ('I', 3)],
    'H': [('F', 7), ('I', 2)],
    'I': [('G', 3), ('H', 2), ('E', 5), ('J', 3)],
    'J': [('E', 5), ('I', 3)]
}

# Step 2: Heuristic Values (For A*)
h_dist = {
    'A': 10, 'B': 8, 'C': 5, 'D': 7, 'E': 3,
    'F': 6, 'G': 5, 'H': 3, 'I': 1, 'J': 0
}

# Step 3: Heuristic Function
def heuristic(node, goal):
    return h_dist[node]


# Step 4: A* Algorithm
def astar(start, goal):

    pq = [(heuristic(start, goal), 0, start, [start])]

    best = {start: 0}
    explored = 0

    while pq:

        f, g, current, path = heapq.heappop(pq)

        if g != best[current]:
            continue

        explored += 1

        if current == goal:
            return path, g, explored

        for neighbor, distance in graph[current]:

            new_g = g + distance

            if neighbor not in best or new_g < best[neighbor]:

                best[neighbor] = new_g
                h = heuristic(neighbor, goal)

                heapq.heappush(
                    pq,
                    (new_g + h, new_g, neighbor, path + [neighbor])
                )

    return None, 0, explored


# Step 5: Uniform Cost Search (UCS)
def ucs(start, goal):

    pq = [(0, start, [start])]

    best = {start: 0}
    explored = 0

    while pq:

        cost, current, path = heapq.heappop(pq)

        if cost != best[current]:
            continue

        explored += 1

        if current == goal:
            return path, cost, explored

        for neighbor, weight in graph[current]:

            new_cost = cost + weight

            if neighbor not in best or new_cost < best[neighbor]:

                best[neighbor] = new_cost

                heapq.heappush(
                    pq,
                    (new_cost, neighbor, path + [neighbor])
                )

    return None, 0, explored


# Step 6: User Input
print("Available Nodes:", list(graph.keys()))

start = input("Enter Start Node: ").upper()
goal = input("Enter Goal Node: ").upper()

# Step 7: Validate Input
if start not in graph or goal not in graph:

    print("Invalid Node! Please enter a valid node.")

else:

    print("\nSelect Algorithm:")
    print("1. A* Search")
    print("2. Uniform Cost Search")

    choice = input("Enter your choice (1/2): ")

    if choice == '1':

        path, cost, explored = astar(start, goal)
        algorithm = "A* Search"

    elif choice == '2':

        path, cost, explored = ucs(start, goal)
        algorithm = "Uniform Cost Search"

    else:
        print("Invalid Choice!")
        path = None

    # Step 8: Display Result
    if path:

        print("\nAlgorithm:", algorithm)
        print("Path Found:", " -> ".join(path))
        print("Total Cost:", cost)
        print("Nodes Explored:", explored)

    elif choice in ['1', '2']:
        print("Path does not exist!")
