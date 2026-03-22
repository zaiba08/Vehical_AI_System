def generate_service_record(vehicle_type, damage, intent):

    if "dent" in damage or intent == "insurance claim":
        priority = "high"
    else:
        priority = "medium"

    return {
        "vehicle_type": vehicle_type,
        "detected_damage": damage,
        "customer_intent": intent,
        "service_priority": priority
    }
