from plim.preprocessing.text import (
    chunk_by_tokens,
    near_duplicates,
    paragraphs,
    sentences,
    to_diplomatic,
    to_normalized,
    tokens,
)


def test_diplomatic_preserves_historical_spelling():
    txt = "Mui señor mio: el cavallo de V. M. está en la hacienda.\r\n"
    out = to_diplomatic(txt)
    assert "Mui" in out and "cavallo" in out and "V. M." in out and "\r" not in out


def test_normalized_repairs_only_digitization_artifacts():
    words = ["uno", "dos", "tres", "cuatro", "cinco", "seis"]
    raw = "".join(f"COSAS AÑEJAS\nTexto de la pá-\ngina {w}.\n{i + 10}\n" for i, w in enumerate(words))
    norm, rep = to_normalized(raw)
    assert "COSAS AÑEJAS" not in norm
    assert "página" in norm
    assert rep.page_numbers_removed == 6 and rep.running_headers_removed == 6 and rep.hyphenations_joined == 6


def test_normalized_removes_invisible_unicode_but_keeps_accents():
    norm, rep = to_normalized("acci​ón ñandú")
    assert norm == "acción ñandú" and rep.invisible_chars_removed == 1


def test_segmentation(narrative):
    assert len(paragraphs(narrative)) == 2
    assert any(s.startswith("¿Quién") for s in sentences(narrative))
    assert "señor" in tokens("Señor mío")


def test_chunking_respects_paragraphs():
    text = "\n\n".join(["palabra " * 300] * 5)
    chunks = chunk_by_tokens(text, size=600)
    assert all(len(tokens(c)) >= 300 for c in chunks)
    assert sum(len(tokens(c)) for c in chunks) == 1500


def test_near_duplicates_detects_editions():
    a = "uno dos tres cuatro cinco seis siete ocho nueve diez once doce " * 5
    b = a + " trece catorce"
    c = "completamente distinto texto sobre otra cosa que no comparte nada en absoluto " * 5
    pairs = near_duplicates({"a": a, "b": b, "c": c}, threshold=0.5)
    assert [(x, y) for x, y, _ in pairs] == [("a", "b")]


def test_paged_running_heads_removed_but_body_kept():
    pages = [
        f"DRAMA HORRENDO. {n}\nY el alcalde salió con su farol en la noche {w}.\n"
        for n, w in zip(range(5, 10), "abcde", strict=True)
    ]
    norm, rep = to_normalized("".join(pages))
    assert "DRAMA HORRENDO" not in norm and norm.count("alcalde") == 5
    assert rep.running_headers_removed == 5


def test_hyphenation_with_trailing_space():
    norm, rep = to_normalized("tenía en- \ntre manos")
    assert norm == "tenía entre manos" and rep.hyphenations_joined == 1


def test_google_books_notice_removed_from_author_text():
    from plim.pipeline import author_units

    raw = (
        "\nThis is a digital copy of a book that was preserved...\nUsage guidelines\n"
        "About Google Book Search\nhttp://books.google.com/\n\nLA CAMPANA DEL HIGO\nEra una noche."
    )
    ((_, text),) = author_units(raw, None)
    assert "Google" not in text and "LA CAMPANA DEL HIGO" in text and "Era una noche." in text
