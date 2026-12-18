"""Kitchen herb planting, harvest and preservation planner (core, stdlib only)."""
import math

# germination_days, days_to_harvest, water_ml_week_per_pot, spacing_cm, ideal_sun_h, preservation
HERBS = {
    "basil": (7, 35, 700, 25, 6, "freeze in oil cubes or pesto"),
    "parsley": (21, 75, 500, 20, 5, "freeze chopped in bags"),
    "cilantro": (10, 45, 600, 20, 5, "use fresh; freeze roots for paste"),
    "mint": (14, 60, 800, 30, 4, "dry leaves for tea"),
    "rosemary": (21, 120, 300, 40, 7, "dry sprigs hanging"),
    "thyme": (14, 90, 300, 25, 7, "dry small bunches"),
}
DEMO = {"herb": "basil", "pots": 4, "sun_hours": 6, "sow_month": 9}


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    herb = str(data.get("herb", ""))
    pots = int(data.get("pots", 0))
    sun = float(data.get("sun_hours", 0))
    sow = int(data.get("sow_month", 0))
    if herb not in HERBS:
        raise ValueError("unknown herb: " + herb)
    if pots < 1 or pots > 200:
        raise ValueError("pots must be in [1, 200]")
    if sun < 0 or sun > 16:
        raise ValueError("sun_hours must be in [0, 16]")
    if sow < 1 or sow > 12:
        raise ValueError("sow_month must be in [1, 12]")
    germ, harvest, water_pot, spacing, ideal_sun, preservation = HERBS[herb]
    # Low sun stretches time to harvest by up to 50%.
    stretch = 1.0 if sun >= ideal_sun else 1.0 + min(0.5, (ideal_sun - sun) * 0.12)
    days = math.ceil(harvest * stretch)
    harvest_month = ((sow - 1 + math.ceil(days / 30)) % 12) + 1
    verdict = "ideal" if sun >= ideal_sun else ("workable" if sun >= ideal_sun - 2 else "too shady")
    warnings = []
    if sun < ideal_sun:
        warnings.append("low_sun")
    if herb == "mint":
        warnings.append("mint_spreads")
    if herb == "cilantro":
        warnings.append("cilantro_bolts")
    if germ >= 21:
        warnings.append("slow_germination")
    return {"herb": herb, "pots": pots, "germination_days": germ,
            "days_to_harvest": days, "harvest_month": harvest_month,
            "water_ml_week": water_pot * pots, "spacing_cm": spacing,
            "sun_verdict": verdict, "preservation": preservation, "warnings": warnings}
