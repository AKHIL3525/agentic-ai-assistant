from agents.entity_extractor_agent import (
    extract_entities
)


queries = [

    "Need AC installation tomorrow in Chennai",

    "Book installation on July 5th at 2 PM in Mumbai",

    "My name is Akhil and I need installation next Monday in Bangalore"
]


for query in queries:

    print("\n" + "=" * 50)

    print(query)

    print("=" * 50)

    result = extract_entities(
        query
    )

    print(result)