
VALID_TRANSITIONS = {
    "created": ["picked_up"],
    "picked_up": ["in_transit"],
    "in_transit": ["out_for_delivery"],
    "out_for_delivery": ["delivered"],
    "delivered": []
}


def monitor_shipment(shipment):

    findings = []

    tracking_id = shipment.get("tracking_id")
    previous_status = shipment.get("previous_status", "").lower()
    current_status = shipment.get("current_status", "").lower()

    previous_location = shipment.get("previous_location", "").lower()
    current_location = shipment.get("current_location", "").lower()

    delivery_count = shipment.get("delivery_confirmation_count", 0)

    if not tracking_id:
        findings.append("Missing shipment tracking ID.")

    if previous_status not in VALID_TRANSITIONS:
        findings.append("Unknown previous shipment status.")

    elif current_status not in VALID_TRANSITIONS[previous_status]:
        findings.append("Unexpected shipment status transition.")

    if previous_location and current_location:
        if previous_location == current_location and current_status == "delivered":
            findings.append(
                "Shipment marked delivered without a location change."
            )

    if delivery_count > 1:
        findings.append("Multiple delivery confirmations detected.")

    if not findings:
        findings.append(
            "No issues found in the configured shipment checks."
        )

    return findings
