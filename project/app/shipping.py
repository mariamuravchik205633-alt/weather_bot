def calculate_shipping(weight: float, zone: str) -> float:
    if zone == "local":
        base_cost = 100.0
        per_kg = 20.0
    elif zone == "regional":
        base_cost = 150.0
        per_kg = 30.0
    elif zone == "global":
        base_cost = 500.0
        per_kg = 50.0
    else:
        raise ValueError(f"Unknown zone: {zone}")
    
    total_cost = base_cost + (per_kg * weight)
    return max(total_cost, 100.0)