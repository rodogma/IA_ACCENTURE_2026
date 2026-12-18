"""Índice local y recuperación de evidencia para documentos extensos.

El índice se construye fuera de una petición web porque una Base de Licitación
puede tener cientos de páginas. En tiempo de consulta solo se abre SQLite y se
entregan al asistente los pasajes pertinentes, nunca el PDF completo.
"""

from __future__ import annotations

import io
import os
import re
import shutil
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

import pymupdf as fitz

LOCAL_STORAGE_ROOT = Path(__file__).resolve().parents[1] / "datos"


DEFAULT_BASE_FILENAMES = ("bases_demo.pdf",)
DEFAULT_CHUNK_SIZE = 2_200
DEFAULT_CHUNK_OVERLAP = 260
DEFAULT_RESULT_LIMIT = 6
INDEX_FILENAME = "bases_licitacion.sqlite3"

STOPWORDS = {
    "a", "al", "ante", "bajo", "con", "contra", "cuál", "cual", "cuáles",
    "cuales", "de", "del", "desde", "donde", "el", "ella", "ellos", "en",
    "entre", "es", "esa", "ese", "esta", "este", "esto", "hay", "la", "las",
    "lo", "los", "me", "mi", "para", "por", "porque", "que", "qué", "se",
    "según", "sin", "sobre", "su", "sus", "un", "una", "unas", "uno", "unos",
    "y", "ya",
}


def _index_path(index_path: str | Path | None = None) -> Path:
    if index_path:
        return Path(index_path)
    configured = os.getenv("CYD_DOCUMENTAL_INDEX_PATH", "").strip()
    if configured:
        return Path(configured)
    return LOCAL_STORAGE_ROOT / "asistente_documental" / INDEX_FILENAME


def configured_document_paths() -> list[Path]:
    """Obtiene las Bases publicadas sin hacer que este módulo dependa de Flask."""

    configured = os.getenv("CYD_DOCUMENTAL_SOURCES", "").strip()
    if configured:
        return [Path(item.strip()) for item in configured.split(";") if item.strip()]

    MANUALES_DIR = LOCAL_STORAGE_ROOT
    filenames = os.getenv("CYD_DOCUMENTAL_BASE_FILENAMES", "").strip()
    names = (
        [item.strip() for item in filenames.split(";") if item.strip()]
        if filenames
        else list(DEFAULT_BASE_FILENAMES)
    )
    return [MANUALES_DIR / name for name in names]


def _connect(index_path: str | Path | None = None) -> sqlite3.Connection:
    path = _index_path(index_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA journal_mode = WAL")
    _ensure_schema(connection)
    return connection


def _ensure_schema(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE IF NOT EXISTS documents (
            source_path TEXT PRIMARY KEY,
            filename TEXT NOT NULL,
            signature TEXT NOT NULL,
            page_count INTEGER NOT NULL DEFAULT 0,
            chunk_count INTEGER NOT NULL DEFAULT 0,
            ocr_pages INTEGER NOT NULL DEFAULT 0,
            indexed_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_path TEXT NOT NULL,
            page_number INTEGER NOT NULL,
            chunk_number INTEGER NOT NULL,
            content TEXT NOT NULL,
            FOREIGN KEY(source_path) REFERENCES documents(source_path)
        );

        CREATE INDEX IF NOT EXISTS idx_chunks_source_page
            ON chunks(source_path, page_number, chunk_number);

        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
            content,
            content='chunks',
            content_rowid='id',
            tokenize='unicode61 remove_diacritics 2'
        );
        """
    )
    connection.commit()


def _file_signature(path: Path) -> str:
    stat = path.stat()
    return f"{stat.st_size}:{stat.st_mtime_ns}"


def _clean_text(value: str) -> str:
    value = str(value or "").replace("\x00", " ")
    value = re.sub(r"[\t\r\f\v]+", " ", value)
    value = re.sub(r" *\n *", "\n", value)
    value = re.sub(r"\n{3,}", "\n\n", value)
    return value.strip()


def _chunk_text(text: str, size: int = DEFAULT_CHUNK_SIZE) -> list[str]:
    """Parte por párrafos cuando sea posible y conserva un pequeño solape."""

    text = _clean_text(text)
    if not text:
        return []

    paragraphs = [item.strip() for item in re.split(r"\n{2,}", text) if item.strip()]
    chunks: list[str] = []
    current = ""
    for paragraph in paragraphs or [text]:
        if len(paragraph) > size:
            if current:
                chunks.append(current)
                current = ""
            start = 0
            while start < len(paragraph):
                end = min(len(paragraph), start + size)
                if end < len(paragraph):
                    boundary = paragraph.rfind(" ", start + size - 220, end)
                    if boundary > start + 600:
                        end = boundary
                piece = paragraph[start:end].strip()
                if piece:
                    chunks.append(piece)
                if end >= len(paragraph):
                    break
                start = max(end - DEFAULT_CHUNK_OVERLAP, start + 1)
            continue

        joined = f"{current}\n\n{paragraph}".strip() if current else paragraph
        if len(joined) <= size:
            current = joined
            continue
        if current:
            chunks.append(current)
        current = paragraph

    if current:
        chunks.append(current)
    return chunks


def _prepare_ocr(language: str):
    """Configura Tesseract y entrega un error accionable antes de procesar cientos de páginas."""

    try:
        import pytesseract
    except ImportError as exc:
        raise RuntimeError("Falta el paquete Python pytesseract.") from exc

    configured = os.getenv("CYD_TESSERACT_CMD", "").strip()
    candidates = [configured] if configured else []
    candidates.extend(
        item
        for item in (
            shutil.which("tesseract"),
            r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe",
            r"C:\\Program Files (x86)\\Tesseract-OCR\\tesseract.exe",
        )
        if item
    )
    executable = next((item for item in candidates if Path(item).is_file()), None)
    if not executable:
        raise RuntimeError(
            "Tesseract OCR no está disponible. Instálalo o configura CYD_TESSERACT_CMD "
            "con la ruta de tesseract.exe."
        )

    pytesseract.pytesseract.tesseract_cmd = str(executable)
    try:
        pytesseract.get_tesseract_version()
        languages = set(pytesseract.get_languages(config=""))
    except Exception as exc:
        raise RuntimeError(f"No se pudo iniciar Tesseract OCR: {exc}") from exc
    if language not in languages:
        raise RuntimeError(
            f"Tesseract no tiene instalado el idioma '{language}'. Idiomas disponibles: "
            f"{', '.join(sorted(languages)) or 'ninguno'}."
        )
    return pytesseract


def _ocr_page(page: fitz.Page, language: str, pytesseract) -> str:
    """Hace OCR de una página sin texto nativo."""

    from PIL import Image

    pixmap = page.get_pixmap(matrix=fitz.Matrix(1.7, 1.7), alpha=False)
    with Image.open(io.BytesIO(pixmap.tobytes("png"))) as image:
        return _clean_text(pytesseract.image_to_string(image, lang=language))


def _extract_pages(path: Path, *, ocr_enabled: bool, ocr_language: str) -> tuple[list[str], int]:
    pages: list[str] = []
    ocr_pages = 0
    pytesseract = None
    with fitz.open(path) as pdf:
        for page in pdf:
            text = _clean_text(page.get_text("text", sort=True))
            # Las Bases antiguas con frecuencia son escaneos. OCR se limita a
            # páginas casi vacías para no reemplazar el texto nativo del PDF.
            if ocr_enabled and len(text) < 35:
                pytesseract = pytesseract or _prepare_ocr(ocr_language)
                ocr_text = _ocr_page(page, ocr_language, pytesseract)
                if ocr_text:
                    text = ocr_text
                    ocr_pages += 1
            pages.append(text)
    return pages, ocr_pages


def _remove_document_chunks(connection: sqlite3.Connection, source_path: str) -> None:
    chunk_ids = [
        row[0]
        for row in connection.execute(
            "SELECT id FROM chunks WHERE source_path = ?", (source_path,)
        ).fetchall()
    ]
    if chunk_ids:
        connection.executemany(
            "INSERT INTO chunks_fts(chunks_fts, rowid, content) VALUES ('delete', ?, ?)",
            [
                (row["id"], row["content"])
                for row in connection.execute(
                    "SELECT id, content FROM chunks WHERE source_path = ?", (source_path,)
                ).fetchall()
            ],
        )
    connection.execute("DELETE FROM chunks WHERE source_path = ?", (source_path,))


def index_documents(
    paths: Iterable[str | Path] | None = None,
    *,
    index_path: str | Path | None = None,
    force: bool = False,
    ocr_enabled: bool | None = None,
    ocr_language: str | None = None,
) -> dict:
    """Extrae e indexa PDFs. Pensado para ejecutarse mediante el script CLI."""

    source_paths = [Path(path) for path in (paths or configured_document_paths())]
    use_ocr = (
        os.getenv("CYD_DOCUMENTAL_OCR", "1").strip().lower() not in {"0", "false", "no"}
        if ocr_enabled is None
        else bool(ocr_enabled)
    )
    language = (ocr_language or os.getenv("CYD_DOCUMENTAL_OCR_LANG", "spa")).strip() or "spa"
    report = {"indexed": [], "skipped": [], "missing": [], "errors": []}

    with closing(_connect(index_path)) as connection:
        for path in source_paths:
            try:
                if not path.is_file():
                    report["missing"].append(str(path))
                    continue
                source_path = str(path.resolve())
                signature = _file_signature(path)
                previous = connection.execute(
                    "SELECT signature, chunk_count FROM documents WHERE source_path = ?",
                    (source_path,),
                ).fetchone()
                if (
                    not force
                    and previous
                    and previous["signature"] == signature
                    and previous["chunk_count"] > 0
                ):
                    report["skipped"].append({"file": path.name, "reason": "sin cambios"})
                    continue

                pages, ocr_pages = _extract_pages(
                    path, ocr_enabled=use_ocr, ocr_language=language
                )
                chunks = [
                    (page_number, chunk_number, chunk)
                    for page_number, page_text in enumerate(pages, start=1)
                    for chunk_number, chunk in enumerate(_chunk_text(page_text), start=1)
                ]
                if not chunks:
                    raise ValueError(
                        "No se extrajo texto. Revisa que el PDF no esté protegido y que OCR esté disponible."
                    )

                _remove_document_chunks(connection, source_path)
                connection.execute(
                    """
                    INSERT INTO documents(
                        source_path, filename, signature, page_count, chunk_count, ocr_pages, indexed_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(source_path) DO UPDATE SET
                        filename=excluded.filename,
                        signature=excluded.signature,
                        page_count=excluded.page_count,
                        chunk_count=excluded.chunk_count,
                        ocr_pages=excluded.ocr_pages,
                        indexed_at=excluded.indexed_at
                    """,
                    (
                        source_path,
                        path.name,
                        signature,
                        len(pages),
                        len(chunks),
                        ocr_pages,
                        datetime.now(timezone.utc).isoformat(),
                    ),
                )
                for page_number, chunk_number, content in chunks:
                    cursor = connection.execute(
                        """
                        INSERT INTO chunks(source_path, page_number, chunk_number, content)
                        VALUES (?, ?, ?, ?)
                        """,
                        (source_path, page_number, chunk_number, content),
                    )
                    connection.execute(
                        "INSERT INTO chunks_fts(rowid, content) VALUES (?, ?)",
                        (cursor.lastrowid, content),
                    )
                connection.commit()
                report["indexed"].append(
                    {
                        "file": path.name,
                        "pages": len(pages),
                        "chunks": len(chunks),
                        "ocr_pages": ocr_pages,
                    }
                )
            except Exception as exc:
                connection.rollback()
                report["errors"].append({"file": str(path), "error": str(exc)})
    return report


def _query_terms(question: str) -> list[str]:
    terms = []
    for term in re.findall(r"[\wáéíóúüñ]{3,}", question.lower(), flags=re.IGNORECASE):
        normalized = term.strip("_ ")
        if normalized and normalized not in STOPWORDS and normalized not in terms:
            terms.append(normalized)
    return terms[:14]


def _fts_query(question: str) -> str:
    # Cada término va entre comillas para que símbolos de búsqueda del usuario
    # no alteren la consulta FTS. OR favorece preguntas expresadas en lenguaje natural.
    return " OR ".join(f'"{term.replace(chr(34), "")}"' for term in _query_terms(question))


def _is_fresh(document: sqlite3.Row) -> bool:
    try:
        return Path(document["source_path"]).is_file() and _file_signature(
            Path(document["source_path"])
        ) == document["signature"]
    except OSError:
        return False


def search_documents(
    question: str,
    *,
    index_path: str | Path | None = None,
    limit: int = DEFAULT_RESULT_LIMIT,
) -> dict:
    """Busca evidencia textual y devuelve su página, sin llamar a ningún LLM."""

    path = _index_path(index_path)
    if not path.is_file():
        return {"status": "not_indexed", "results": [], "documents": []}

    query = _fts_query(question)
    if not query:
        return {"status": "no_query_terms", "results": [], "documents": []}

    with closing(_connect(path)) as connection:
        documents = connection.execute(
            "SELECT * FROM documents ORDER BY filename COLLATE NOCASE"
        ).fetchall()
        if not documents:
            return {"status": "not_indexed", "results": [], "documents": []}
        stale_documents = [row["filename"] for row in documents if not _is_fresh(row)]
        if stale_documents:
            return {
                "status": "stale",
                "results": [],
                "documents": [dict(row) for row in documents],
                "stale_documents": stale_documents,
            }

        rows = connection.execute(
            """
            SELECT c.source_path, d.filename, c.page_number, c.chunk_number, c.content,
                   bm25(chunks_fts) AS rank
            FROM chunks_fts
            JOIN chunks c ON c.id = chunks_fts.rowid
            JOIN documents d ON d.source_path = c.source_path
            WHERE chunks_fts MATCH ?
            ORDER BY rank, c.page_number, c.chunk_number
            LIMIT ?
            """,
            (query, max(1, min(int(limit), 10))),
        ).fetchall()
    return {
        "status": "ready" if rows else "no_match",
        "results": [dict(row) for row in rows],
        "documents": [dict(row) for row in documents],
    }
