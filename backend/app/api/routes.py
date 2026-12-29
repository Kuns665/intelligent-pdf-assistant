
from fastapi import APIRouter, UploadFile, File, HTTPException
from pypdf import PdfReader
from pathlib import Path
from pydantic import BaseModel
import shutil

from app.rag.rag_service import RAGService
from app.services.pdf_processor import PDFProcessor
from app.services.history_service import HistoryService

router = APIRouter()

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

history_service = HistoryService()


class QuestionRequest(BaseModel):
    question: str


# Importer et indexer un PDF
@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Veuillez envoyer un fichier PDF."
        )

    filename = Path(file.filename).name
    file_path = UPLOAD_DIR / filename

    try:
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        reader = PdfReader(str(file_path))
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="Aucun texte exploitable trouvé dans ce PDF."
            )

        pdf_processor = PDFProcessor()
        processing_result = pdf_processor.process_pdf(str(file_path))

        return {
            "success": True,
            "filename": filename,
            "pages": len(reader.pages),
            "characters_extracted": len(text),
            "chunks_created": processing_result["chunks_created"],
            "message": "PDF importé et indexé avec succès dans ChromaDB."
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors du traitement du PDF : {str(e)}"
        )

    finally:
        await file.close()


# Poser une question et sauvegarder la conversation
@router.post("/ask")
def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="La question ne peut pas être vide."
        )

    try:
        rag_service = RAGService()

        result = rag_service.ask(
            question=request.question
        )

        history_service.save_conversation(
            question=request.question,
            answer=result.get("answer", ""),
            sources=result.get("sources", [])
        )

        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la génération de la réponse : {str(e)}"
        )


# Récupérer toutes les conversations
@router.get("/conversations")
def get_conversations():

    try:
        return {
            "success": True,
            "conversations": history_service.get_history()
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la récupération de l'historique : {str(e)}"
        )


# Supprimer une conversation
@router.delete("/conversations/{conversation_id}")
def delete_conversation(conversation_id: int):

    try:
        deleted = history_service.delete_conversation(conversation_id)

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Conversation introuvable."
            )

        return {
            "success": True,
            "message": "Conversation supprimée."
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la suppression : {str(e)}"
        )


# Vider tout l'historique
@router.delete("/conversations")
def clear_history():

    try:
        history_service.clear_history()

        return {
            "success": True,
            "message": "Historique supprimé avec succès."
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la suppression de l'historique : {str(e)}"
        )
