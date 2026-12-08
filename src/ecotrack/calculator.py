"""Transparent educational carbon-footprint calculations and suggestions."""

DIET_FACTORS = {
    "Mostly plant-based": 80.0,
    "Mixed": 150.0,
    "Meat-heavy": 230.0,
}

def category_breakdown(electricity_kwh, car_km, public_transport_km, flight_segments,
                       diet, waste_kg, household_size):
    household_size = max(1, int(household_size))
    return {
        "Electricity": max(0, float(electricity_kwh)) * 0.7 / household_size,
        "Private travel": max(0, float(car_km)) * 0.18,
        "Public transport": max(0, float(public_transport_km)) * 0.05,
        "Flights": max(0, int(flight_segments)) * 250.0,
        "Diet": DIET_FACTORS.get(diet, DIET_FACTORS["Mixed"]),
        "Waste": max(0, float(waste_kg)) * 0.5,
    }

def calculate_footprint(**kwargs):
    return sum(category_breakdown(**kwargs).values())

def get_recommendations(inputs, breakdown):
    tips = []
    if breakdown["Electricity"] >= 50:
        tips.append("Reduce electricity use: switch off idle devices, use efficient lighting, and review cooling settings.")
    else:
        tips.append("Keep monitoring electricity use and choose efficient appliances when replacing old ones.")
    if inputs["car_km"] > 200:
        tips.append("Combine errands, carpool, walk or cycle for short journeys where practical.")
    if inputs["public_transport_km"] < 50 and inputs["car_km"] > 100:
        tips.append("Try replacing one private-vehicle trip each week with public transport.")
    if inputs["flight_segments"] > 0:
        tips.append("For suitable trips, compare rail or video-call alternatives before booking a flight.")
    if inputs["diet"] == "Meat-heavy":
        tips.append("Try adding a few plant-based meals each week if that suits your dietary needs.")
    if inputs["waste_kg"] > 20:
        tips.append("Reduce avoidable packaging, reuse items, and separate recyclable or compostable waste where facilities exist.")
    if not tips:
        tips.append("Keep tracking your monthly activity and focus on the category with the largest contribution.")
    return tips
