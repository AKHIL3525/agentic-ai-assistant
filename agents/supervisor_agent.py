def supervisor_agent(intent: str):

    routes = {
        "warranty_claim": [
            "product",
            "warranty",
            "response"
        ],

        "general_information": [
            "technology",
            "response"
        ],

        "technical_issue": [
            "product",
            "technology",
            "response"
        ],

        "installation_request": [
            "scheduling",
            "response"
        ],

        "spare_part_inquiry": [
            "inventory",
            "response"
        ]
    }

    return routes.get(
        intent,
        ["response"]
    )