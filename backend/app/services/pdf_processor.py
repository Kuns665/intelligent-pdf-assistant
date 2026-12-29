from pathlib import Path
from pypdf import PdfReader

from app.services.chunking import split_text
from app.services.embedding import EmbeddingService
from app.services.vector_store import VectorStore


class PDFProcessor:

    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()

    def process_pdf(self, file_path: str):

        reader = PdfReader(file_path)

        # Extraire tout le texte en conservant les numéros de page
        pages_text = []

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text() or ""

            if text.strip():
                pages_text.append({
                    "page": page_number,
                    "text": text
                })

        all_chunks = []
        all_metadatas = []

        # Regrouper les pages voisines
        for i in range(len(pages_text)):

            current_page = pages_text[i]

            next_page_text = ""

            if i + 1 < len(pages_text):
                next_page_text = pages_text[i + 1]["text"]

            combined_text = (
                current_page["text"]
                + "\n\n"
                + next_page_text
            )

            chunks = split_text(
                combined_text,
                chunk_size=1500,
                overlap=300
            )

            for chunk in chunks:

                all_chunks.append(chunk)

                all_metadatas.append({
                    "page": current_page["page"],
                    "document": Path(file_path).name
                })

        if not all_chunks:
            raise ValueError("Aucun texte exploitable trouvé dans ce PDF.")

        embeddings = self.embedding_service.generate_embeddings(
            all_chunks
        )

        self.vector_store.add_documents(
            chunks=all_chunks,
            embeddings=embeddings,
            document_name=Path(file_path).name,
            metadatas=all_metadatas
        )

        return {
            "filename": Path(file_path).name,
            "pages": len(reader.pages),
            "chunks_created": len(all_chunks),
            "message": "PDF traité et indexé avec succès."
        }