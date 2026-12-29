from pathlib import Path
from app.services.pdf_processor import PDFProcessor


def test_process_pdf():

    pdf_path = Path("data/uploads/BOKY FINAL.doc.pdf")

    assert pdf_path.exists(), "Le fichier PDF de test est introuvable."

    processor = PDFProcessor()

    result = processor.process_pdf(str(pdf_path))

    print(result)

    assert result["pages"] == 111
    assert result["chunks_created"] > 0
    assert result["message"] == "PDF traité et indexé avec succès."