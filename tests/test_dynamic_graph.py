import warnings
import uuid
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")



from graph.workflow import graph

queries = [

    # ------------------------
    # Warranty
    # ------------------------
    "What warranty does AH-X18PEV have?",

    # ------------------------
    # Product
    # ------------------------
    "Tell me about AH-X18PEV",

    # ------------------------
    # Technology
    # ------------------------
    "Explain Plasmacluster technology",

    "How does J-Tech Inverter work?",

    # ------------------------
    # Inventory
    # ------------------------
    "Is Fan Motor available in Mumbai?",

    "Do you have Compressor 1.5 Ton in Delhi?",

    "Is WiFi Module available?",

    # ------------------------
    # Installation
    # ------------------------
    "Need AC installation tomorrow in Chennai",

    "Book installation on July 5th at 2 PM in Mumbai",

    "My name is Akhil and I need installation next Monday in Bangalore",

    # ------------------------
    # Technical Issues
    # ------------------------
    "My AC is still not cooling after service",

    "My name is Akhil and my AC is leaking water",

    "Indoor unit is making loud noise",

    # ------------------------
    # Mixed Queries
    # ------------------------
    "Tell me about AH-X18PEV and its warranty",

    "Explain Plasmacluster technology and warranty",

    "Is Fan Motor available and can someone install it tomorrow?",

    # ------------------------
    # Unknown Queries
    # ------------------------
    "Can I connect my AC to Alexa?",

    "Which AC is best for a 250 square feet room?",

    "Do you provide AMC services?",

    # ------------------------
    # Edge Cases
    # ------------------------
    "",

    "Hello",

    "Thanks",

    "?????",

]

for query in queries:

    print("\n" + "=" * 80)
    print("QUERY:")
    print(query)

    try:

        result = graph.invoke(
            {
                "query": query
            }
        )

        print("\nINTENT:")
        print(result.get("intent"))

        print("\nENTITIES:")
        print(result.get("entities"))

        print("\nFINAL RESPONSE:")
        print(result.get("final_response"))

    except Exception as e:

        print("\nFAILED")
        print(type(e).__name__)
        print(e)