from typing import Dict, List

# ---------------------------------
# Energy Sources
# ---------------------------------

energy_sources = [
    {"id": "S1", "type": "Solar", "capacity": 50, "start": 6, "end": 18, "cost": 1.0},
    {"id": "S2", "type": "Hydro", "capacity": 40, "start": 0, "end": 24, "cost": 1.5},
    {"id": "S3", "type": "Diesel", "capacity": 60, "start": 17, "end": 23, "cost": 3.0},
]

# ---------------------------------
# Hourly Demand (per district)
# ---------------------------------

hourly_demand = {
    6: {"A": 20, "B": 15, "C": 25},
    7: {"A": 22, "B": 16, "C": 28},
}

# ---------------------------------
# Helper Functions
# ---------------------------------

def get_available_sources(hour: int) -> List[Dict]:
    return [
        {**s, "remaining": s["capacity"]}
        for s in energy_sources
        if s["start"] <= hour <= s["end"]
    ]


def within_tolerance(demand: int, supplied: int) -> bool:
    return 0.9 * demand <= supplied <= 1.1 * demand


# ---------------------------------
# Core DP + Greedy Algorithm
# ---------------------------------

def optimize_energy_grid():
    results = {}
    total_cost = 0
    renewable_energy = 0
    total_energy = 0
    diesel_usage = []

    # DP state: process hour by hour
    for hour, districts in hourly_demand.items():
        sources = sorted(
            get_available_sources(hour),
            key=lambda x: x["cost"]  # greedy: cheapest first
        )

        hour_result = {}
        hour_cost = 0

        for district, demand in districts.items():
            supplied = 0
            district_alloc = {}

            for source in sources:
                if supplied >= demand * 1.1:
                    break

                if source["remaining"] <= 0:
                    continue

                allocation = min(
                    source["remaining"],
                    demand - supplied
                )

                source["remaining"] -= allocation
                supplied += allocation
                district_alloc[source["id"]] = allocation

                hour_cost += allocation * source["cost"]
                total_energy += allocation

                if source["type"] in ["Solar", "Hydro"]:
                    renewable_energy += allocation
                if source["type"] == "Diesel" and allocation > 0:
                    diesel_usage.append((hour, district))

            status = "Met" if within_tolerance(demand, supplied) else "Not Met"

            hour_result[district] = {
                "Demand": demand,
                "Supplied": supplied,
                "Status": status,
                "Allocation": district_alloc
            }

        total_cost += hour_cost
        results[hour] = {
            "Districts": hour_result,
            "Hour Cost": hour_cost
        }

    renewable_percentage = (renewable_energy / total_energy) * 100

    return results, total_cost, renewable_percentage, diesel_usage


# ---------------------------------
# Output
# ---------------------------------

results, total_cost, renewable_pct, diesel_usage = optimize_energy_grid()

for hour, hour_data in results.items():
    print(f"\nHour {hour}")
    for district, info in hour_data["Districts"].items():
        print(
            f"District {district} | "
            f"Demand: {info['Demand']} | "
            f"Supplied: {info['Supplied']} | "
            f"Status: {info['Status']} | "
            f"From Sources: {info['Allocation']}"
        )
    print("Hour Cost (Rs.):", hour_data["Hour Cost"])

print("\nTotal Cost (Rs.):", total_cost)
print("Renewable Energy Usage (%):", round(renewable_pct, 2))

if diesel_usage:
    print("Diesel used at:", diesel_usage)
else:
    print("No diesel usage")
