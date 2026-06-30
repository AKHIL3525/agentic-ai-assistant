from services.inventory_service import find_part


def inventory_agent(part_name: str):

    parts = find_part(part_name)

    if not parts:
        return (
            f"Sorry, the spare part '{part_name}' "
            f"is currently unavailable."
        )

    item = parts[0]

    return f"""
Spare Part Availability

Part Name: {item['part_name']}

Warehouse: {item['warehouse_name']}

City: {item['city']}

Available Stock: {item['stock']} units
"""