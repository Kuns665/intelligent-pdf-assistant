
from app.services.embedding import EmbeddingService
from app.services.vector_store import VectorStore
from app.services.llm_service import LLMService


class RAGService:

    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()
        self.llm_service = LLMService()

    def ask(self, question: str):

        # 1. Transformer la question en embedding
        query_embedding = self.embedding_service.generate_query_embedding(
            question
        )

        # 2. Rechercher les passages pertinents
        results = self.vector_store.search(
            query_embedding=query_embedding,
            n_results=10
        )

        if not results or not results.get("documents") or not results["documents"][0]:
            return {
                "question": question,
                "answer": "Aucun passage pertinent trouvé dans les documents.",
                "sources": []
            }

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]

        # 3. Préparer les passages récupérés
        context_documents = list(documents)
        context_metadatas = list(metadatas)

        # 4. Récupérer les chunks voisins du passage le plus pertinent
        first_metadata = metadatas[0]

        document_name = first_metadata.get("document")
        page_number = first_metadata.get("page")

        if document_name and page_number is not None:

            nearby_pages = range(
                max(1, page_number - 1),
                page_number + 3
            )

            nearby_results = self.vector_store.collection.get(
                where={"document": document_name},
                include=["documents", "metadatas"]
            )

            for document, metadata in zip(
                nearby_results["documents"],
                nearby_results["metadatas"]
            ):

                if metadata.get("page") in nearby_pages:

                    if document not in context_documents:

                        context_documents.append(document)
                        context_metadatas.append(metadata)

        # 5. Construire le contexte pour Qwen
        context = "\n\n".join(context_documents)

        # 6. Générer la réponse avec le LLM
        answer = self.llm_service.generate_response(
            question=question,
            context=context
        )

        # 7. Récupérer les sources sans doublons
        sources = []
        seen_sources = set()

        for metadata in context_metadatas:

            source = (
                metadata.get("document"),
                metadata.get("page")
            )

            if source not in seen_sources:

                seen_sources.add(source)

                sources.append({
                    "document": source[0],
                    "page": source[1]
                })

        # 8. Retourner la réponse et les sources
        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }
