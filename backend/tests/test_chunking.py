from app.services.chunking import split_text


def test_split_text():
    text = "A" * 2500

    chunks = split_text(text)

    assert len(chunks) == 4
    assert all(len(chunk) <= 1000 for chunk in chunks)


def test_empty_text():
    assert split_text("") == []


def test_invalid_overlap():
    try:
        split_text("Bonjour", chunk_size=100, overlap=100)
        assert False
    except ValueError:
        assert True