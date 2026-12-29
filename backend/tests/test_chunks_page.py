from app.services.vector_store import VectorStore


def test_inspect_chunks():

    vector_store = VectorStore()

    for page in [25, 26, 27]:

        results = vector_store.collection.get(
            where={"page": page},
            include=["documents", "metadatas"]
        )

        print(f"\n========== CHUNKS PAGE {page} ==========")

        for document in results["documents"]:

            print("\n------------------------------")
            print(document)