from pypdf import PdfReader

pdf_path = "data/uploads/BOKY FINAL.doc.pdf"

reader = PdfReader(pdf_path)

for page_number in [25, 26]:
    page = reader.pages[page_number]

    print(f"\n========== PAGE {page_number + 1} ==========")
    print(page.extract_text() or "Aucun texte trouvé")