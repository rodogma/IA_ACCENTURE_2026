from servicio.indice import _chunk_text, _fts_query, search_documents, index_documents
from servicio.preparar import preparar


def test_filtros():
    assert _fts_query('de OR "folio"') == '"folio"'
    assert _fts_query("el y de") == ""


def test_fragmentos():
    trozos = _chunk_text("a"*4000)
    assert len(trozos) > 1 and all(len(t) <= 2200 for t in trozos)


def test_incremental(tmp_path):
    preparar(tmp_path)
    assert preparar(tmp_path)["skipped"]
    assert search_documents("folio", index_path=tmp_path/"nada")["status"] == "not_indexed"


def test_pdf_invalido(tmp_path):
    pdf = tmp_path/"malo.pdf"
    pdf.write_bytes(b"invalido")
    assert index_documents([pdf], index_path=tmp_path/"demo.db", ocr_enabled=False)["errors"]
