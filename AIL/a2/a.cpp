#include <iostream>
#include <vector>
#include <string>

using namespace std;

// Structure representing a Parking Slot
struct Slot {
    int id;
    string type;       // "Compact", "Large", or "EV"
    int distance;      // Distance from entrance (in meters)
    bool isOccupied;
};

// Structure representing an incoming Vehicle
struct Vehicle {
    string plate;
    string type;       // "Compact", "Large", or "EV"
    bool isVIP;        // Constraint: VIPs must park within 20m of entrance
};

// Hard Constraints Check Function
bool isValid(const Vehicle& v, const Slot& s) {
    // Constraint 1: Slot must be empty
    if (s.isOccupied) return false;

    // Constraint 2: Vehicle type & size compatibility
    // - EVs require EV charging slots
    // - Large vehicles (SUVs) only fit in Large slots
    // - Compact cars can fit in Compact or Large slots (not EV slots)
    if (v.type == "EV" && s.type != "EV") return false;
    if (v.type == "Large" && s.type != "Large") return false;
    if (v.type == "Compact" && s.type == "EV") return false;

    // Constraint 3: VIP proximity constraint
    if (v.isVIP && s.distance > 20) return false;

    return true;
}

// Backtracking CSP Solver to allocate slots to all vehicles
bool allocateParking(int vIdx, const vector<Vehicle>& vehicles, vector<Slot>& slots, vector<int>& assignment) {
    // Base Case: All vehicles have been successfully assigned a valid slot
    if (vIdx == vehicles.size()) {
        return true;
    }

    // Try assigning vehicle 'vIdx' to each available slot
    for (int sIdx = 0; sIdx < slots.size(); sIdx++) {
        if (isValid(vehicles[vIdx], slots[sIdx])) {
            // 1. Assign slot
            slots[sIdx].isOccupied = true;
            assignment[vIdx] = slots[sIdx].id;

            // 2. Recurse for the next vehicle
            if (allocateParking(vIdx + 1, vehicles, slots, assignment)) {
                return true;
            }

            // 3. Backtrack if this choice leads to a dead end later
            slots[sIdx].isOccupied = false;
            assignment[vIdx] = -1;
        }
    }

    return false; // No valid slot found for this vehicle
}

int main() {
    // Define available parking slots in the smart lot
    vector<Slot> slots = {
        {101, "Compact", 10, false},
        {102, "EV",      15, false},
        {103, "Large",   18, false},
        {104, "Compact", 30, false},
        {105, "Large",   40, false}
    };

    // Define incoming vehicles with specific constraints
    vector<Vehicle> vehicles = {
        {"MH12-AB-1111", "Compact", false}, // Can take 101 or 104
        {"MH12-CD-2222", "Compact", true},  // VIP: MUST take 101 (<= 20m)
        {"MH12-EV-3333", "EV",      false}, // Must take 102 (EV)
        {"MH12-LG-4444", "Large",   true}   // VIP + Large: MUST take 103
    };

    vector<int> assignment(vehicles.size(), -1);

    cout << "--- Smart Parking Allocation System ---\n\n";

    if (allocateParking(0, vehicles, slots, assignment)) {
        cout << "Optimal Constraint-Satisfying Allocation Found:\n";
        for (int i = 0; i < vehicles.size(); i++) {
            cout << "Vehicle " << vehicles[i].plate 
                 << " (" << vehicles[i].type << (vehicles[i].isVIP ? ", VIP" : "") << ")"
                 << " -> Assigned Slot #" << assignment[i] << endl;
        }
    } else {
        cout << "Allocation Failed: Cannot satisfy constraints for all vehicles.\n";
    }

    return 0;
}