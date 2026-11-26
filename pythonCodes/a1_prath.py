import math
import heapq

# Step 1: Define cities with coordinates
cities = {
    "Pune": (0, 0),
    "Mumbai": (-120, 0),
    "Nashik": (-100, 140),
    "Surat": (-260, 80),
    "Ahmedabad": (-400, 180),
    "Goa": (0, -300),
    "Kolhapur": (0, -180),
    "Bengaluru": (250, -450),
    "Hyderabad": (300, -100),
    "Nagpur": (500, 100)
}

# Step 2: Define roads
roads = [
    ("Pune", "Mumbai"),
    ("Pune", "Nashik"),
    ("Mumbai", "Nashik"),
    ("Mumbai", "Surat"),
    ("Nashik", "Surat"),
    ("Surat", "Ahmedabad"),
    ("Pune", "Goa"),
    ("Pune", "Kolhapur"),
    ("Kolhapur", "Goa"),
    ("Kolhapur", "Bengaluru"),
    ("Pune", "Hyderabad"),
    ("Hyderabad", "Bengaluru"),
    ("Hyderabad", "Nagpur"),
    ("Nagpur", "Ahmedabad")
]

# Step 3: Calculate straight-line distance
def heuristic(a, b):
    x1, y1 = cities[a]
    x2, y2 = cities[b]
    return math.sqrt((x2-x1)**2 + (y2-y1)**2)

# Step 4: Create weighted graph
graph = {city: [] for city in cities}

for a, b in roads:
    cost = round(heuristic(a, b) * 1.2, 2)
    graph[a].append((b, cost))
    graph[b].append((a, cost))

# Step 5: Uniform Cost Search (UCS)
def ucs(start, goal):
    pq = [(0, start, [start])]
    visited = set()
    explored = 0

    while pq:
        cost, current, path = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)
        explored += 1

        if current == goal:
            return path, cost, explored

        for neighbor, distance in graph[current]:
            if neighbor not in visited:
                heapq.heappush(
                    pq, (cost + distance, neighbor, path + [neighbor])
                )

    return None, 0, explored

# Step 6: A* Search Algorithm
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
                    pq, (new_g + h, new_g, neighbor, path + [neighbor])
                )

    return None, 0, explored

# Step 7: Take user input
print("Available Cities:", ", ".join(cities.keys()))

start = input("\nEnter starting city: ").strip().title()
goal = input("Enter destination city: ").strip().title()

if start not in cities or goal not in cities:
    print("Invalid city name!")

elif start == goal:
    print("Starting city and destination are the same.")

else:
    # UCS result
    path1, cost1, nodes1 = ucs(start, goal)

    print("\n--- UNINFORMED SEARCH (UCS) ---")

    if path1:
        print("Path:", " -> ".join(path1))
        print("Total Distance:", round(cost1, 2), "km")
        print("Nodes Explored:", nodes1)
    else:
        print("No path found!")

    # A* result
    path2, cost2, nodes2 = astar(start, goal)

    print("\n--- INFORMED SEARCH (A*) ---")

    if path2:
        print("Path:", " -> ".join(path2))
        print("Total Distance:", round(cost2, 2), "km")
        print("Nodes Explored:", nodes2)
    else:
        print("No path found!")