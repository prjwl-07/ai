
# INTELLIGENT TRAFFIC CONTROL SYSTEM

# Step 1: Define traffic directions
directions = ['North', 'South', 'East', 'West']


# Step 2: Calculate traffic priority
def calculate_priority(vehicles, waiting_time, emergency):
    priority = (vehicles * 2) + waiting_time + (emergency * 50)
    return priority


# Step 3: Classify traffic density
def traffic_density(vehicles):

    if vehicles <= 5:
        return "Low"

    elif vehicles <= 15:
        return "Medium"

    else:
        return "High"


# Step 4: Calculate green signal time
def calculate_green_time(vehicles, waiting_time):

    density = traffic_density(vehicles)

    if density == "Low":
        green_time = 15

    elif density == "Medium":
        green_time = 30

    else:
        green_time = 45

    if waiting_time > 60:
        green_time += 10

    return green_time


# Step 5: Main traffic control system
traffic_data = {}

print("===== INTELLIGENT TRAFFIC CONTROL SYSTEM =====")

for direction in directions:

    print("\nEnter details for", direction)

    vehicles = int(input("Enter number of vehicles: "))

    waiting_time = int(input("Enter waiting time (seconds): "))

    emergency = int(input("Enter number of emergency vehicles: "))

    # Calculate priority
    priority = calculate_priority(
        vehicles, waiting_time, emergency
    )

    # Calculate green time
    green_time = calculate_green_time(vehicles, waiting_time)

    # Store traffic information
    traffic_data[direction] = {
        'vehicles': vehicles,
        'waiting_time': waiting_time,
        'emergency': emergency,
        'priority': priority,
        'green_time': green_time
    }


# Step 6: Display traffic analysis
print("\n===== TRAFFIC ANALYSIS =====")

for direction, data in traffic_data.items():

    print("\nDirection:", direction)
    print("Vehicles:", data['vehicles'])
    print("Emergency Vehicles:", data['emergency'])
    print("Traffic Density:", traffic_density(data['vehicles']))
    print("Waiting Time:", data['waiting_time'], "seconds")
    print("Priority:", data['priority'])
    print("Green Signal Time:", data['green_time'], "seconds")


# Step 7: Select direction with highest priority
best_direction = max(
    traffic_data,
    key=lambda x: traffic_data[x]['priority']
)


# Step 8: Display final signal decision
print("\n===== TRAFFIC SIGNAL DECISION =====")

print("Green Signal:", best_direction)

print(
    "Green Time:",
    traffic_data[best_direction]['green_time'],
    "seconds"
)

print("Other directions: RED")

