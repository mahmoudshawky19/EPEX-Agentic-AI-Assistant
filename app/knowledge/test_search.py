from app.knowledge.vector_store import VectorStoreService


def main():

    vector_service = VectorStoreService()

    query = "Which tool can extract Instagram followers?"

    results = vector_service.search(
        query=query,
        k=3
    )

    print("\n" + "=" * 60)
    print("QUERY:")
    print(query)
    print("=" * 60)

    for index, document in enumerate(results, start=1):

        print(f"\n--- Result {index} ---")

        print(
            "Source:",
            document.metadata.get("source")
        )

        print(
            document.page_content
        )


if __name__ == "__main__":
    main()