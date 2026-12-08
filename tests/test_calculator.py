from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ecotrack.calculator import calculate_footprint, category_breakdown

def test_footprint_is_nonnegative():
    inputs = {"electricity_kwh":150, "car_km":100, "public_transport_km":50,
              "flight_segments":0, "diet":"Mixed", "waste_kg":10, "household_size":2}
    assert calculate_footprint(**inputs) >= 0

def test_category_values_sum_to_total():
    inputs = {"electricity_kwh":150, "car_km":100, "public_transport_km":50,
              "flight_segments":0, "diet":"Mixed", "waste_kg":10, "household_size":2}
    assert sum(category_breakdown(**inputs).values()) == calculate_footprint(**inputs)
