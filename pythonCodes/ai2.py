
# SMART PARKING ALLOCATION SYSTEM

# Step 1: Define parking slots with constraints

# Each parking slot is represented using a dictionary.
# id         = Unique parking slot number
# type       = Type of vehicle allowed
# ev         = EV charging facility available or not
# accessible = Accessible parking available or not
# occupied   = Whether the slot is already occupied

parking_slots = [
    {'id': 1, 'type': 'Bike', 'ev': False, 'accessible': False, 'occupied': False},
    {'id': 2, 'type': 'Car', 'ev': False, 'accessible': False, 'occupied': False},
    {'id': 3, 'type': 'Car', 'ev': True,  'accessible': False, 'occupied': False},
    {'id': 4, 'type': 'SUV', 'ev': False, 'accessible': False, 'occupied': False},
    {'id': 5, 'type': 'Car', 'ev': False, 'accessible': True,  'occupied': False},
    {'id': 6, 'type': 'SUV', 'ev': True,  'accessible': False, 'occupied': False},
    {'id': 7, 'type': 'Bike', 'ev': False, 'accessible': False, 'occupied': False},
    {'id': 8, 'type': 'Car', 'ev': True,  'accessible': True,  'occupied': False}
]


# Step 2: Display available parking slots

def display_slots():

    # Display heading
    print("\nAvailable Parking Slots:")

    # Traverse all parking slots one by one
    for slot in parking_slots:

        # Check whether the current slot is empty
        if not slot['occupied']:

            # Display only unoccupied slots
            print(slot)


# Step 3: Define parking allocation function

# Takes vehicle type, EV requirement and accessibility requirement
def allocate_parking(vehicle_type, need_ev, need_accessible):

    # Check every parking slot one by one
    for slot in parking_slots:

        # Check all parking constraints:
        # 1. Slot must not be occupied
        # 2. Slot type must match vehicle type
        # 3. If EV is required, slot must have EV charging
        # 4. If accessibility is required, slot must be accessible

        if (not slot['occupied']
            and slot['type'] == vehicle_type
            and (not need_ev or slot['ev'])
            and (not need_accessible or slot['accessible'])):

            # Mark the selected slot as occupied
            slot['occupied'] = True

            # Display successful allocation message
            print("\nParking Slot Allocated Successfully!")

            # Display allocated slot number
            print("Allocated Slot:", slot['id'])

            # Display vehicle type
            print("Vehicle Type:", vehicle_type)

            # Return allocated slot ID
            return slot['id']

    # If no slot satisfies all constraints
    print("\nNo suitable parking slot available!")

    return None


# Step 4: Release parking slot

# Takes parking slot ID as input
def release_parking(slot_id):

    # Search for the given slot ID
    for slot in parking_slots:

        # Check whether the slot exists and is occupied
        if slot['id'] == slot_id and slot['occupied']:

            # Mark the slot as available
            slot['occupied'] = False

            # Display successful release message
            print("\nParking Slot", slot_id, "released successfully!")

            return

    # If slot is invalid or already empty
    print("\nInvalid or already empty slot!")


# Step 5: Main program

# Infinite loop to continuously run the parking system
while True:

    # Display menu options
    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Allocate Parking")
    print("2. Release Parking")
    print("3. Display Available Slots")
    print("4. Exit")

    # Take choice from user
    choice = input("Enter your choice: ")


    # Option 1: Allocate parking

    if choice == '1':

        # Take vehicle type from user
        vehicle_type = input(
            "Enter vehicle type (Bike/Car/SUV): "
        ).capitalize()

        # Validate vehicle type
        if vehicle_type not in ['Bike', 'Car', 'SUV']:

            print("Invalid vehicle type!")

            # Skip remaining statements and restart loop
            continue

        # Ask whether EV charging is required
        # Converts yes/no input into True/False
        need_ev = input(
            "Do you need EV charging? (yes/no): "
        ).lower() == 'yes'

        # Ask whether accessible parking is required
        need_accessible = input(
            "Do you need accessible parking? (yes/no): "
        ).lower() == 'yes'

        # Call allocation function with user requirements
        allocate_parking(
            vehicle_type,
            need_ev,
            need_accessible
        )


    # Option 2: Release parking

    elif choice == '2':

        # Take slot ID from user
        slot_id = int(input("Enter slot ID to release: "))

        # Call release function
        release_parking(slot_id)


    # Option 3: Display available parking slots

    elif choice == '3':

        # Call display function
        display_slots()


    # Option 4: Exit the program

    elif choice == '4':

        print("Thank you for using Smart Parking System!")

        # Terminate the while loop
        break


    # If user enters an invalid menu choice

    else:

        print("Invalid choice! Please try again.")
