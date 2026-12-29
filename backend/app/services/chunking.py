def split_text(text: str, chunk_size: int = 1000, overlap: int = 200):
    """
    Découpe un texte en chunks avec chevauchement.

    chunk_size : taille maximale approximative d'un morceau.
    overlap : nombre de caractères répétés entre deux morceaux.
    """

    if not text:
        return []

    if overlap >= chunk_size:
        raise ValueError("overlap doit être inférieur à chunk_size")

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks