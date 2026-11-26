#include <iostream>
#include <algorithm>
#include <string>

using namespace std;

int getGreenTime(int vehicles, int waitTime) {
    // 1. FUZZIFICATION (Simple 0.0 to 1.0 scores)
    double low = 0.0, medium = 0.0, high = 0.0;

    if (vehicles <= 15) {
        low = 1.0 - (vehicles / 15.0);      // 1.0 at 0 cars -> 0.0 at 15 cars
    }
    if (vehicles > 10 && vehicles < 40) {
        medium = 1.0 - abs(vehicles - 25) / 15.0; // Peaks (1.0) at 25 cars
    }
    if (vehicles >= 30) {
        high = min(1.0, (vehicles - 30) / 15.0);  // Rises from 30 -> 1.0 at 45+ cars
    }

    // 2. DEFUZZIFICATION (Weighted Average: Low=10s, Med=25s, High=45s)
    double total = low + medium + high;
    double greenTime = (low * 10 + medium * 25 + high * 45) / total;

    // 3. UNCERTAINTY ADJUSTMENT (Bonus time if waiting too long)
    if (waitTime > 40) {
        greenTime += 10;
    }

    // Keep final time between 10s and 60s
    return max(10, min(60, (int)greenTime));
}

int main() {
    string lanes[4] = {"North", "South", "East", "West"};
    int vehicles, waitTime;

    for (int i = 0; i < 4; i++) {
        cout << "\n" << lanes[i] << " Lane - Vehicles & Wait Time (sec): ";
        cin >> vehicles >> waitTime;

        int green = getGreenTime(vehicles, waitTime);
        cout << "-> GREEN: " << green << "s | YELLOW: 3s | Others: RED\n";
    }

    return 0;
}