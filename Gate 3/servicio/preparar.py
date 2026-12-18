"""Construye el corpus de demostración fuera de la petición."""
from .indice import LOCAL_STORAGE_ROOT, index_documents, fitz

PAGINAS = (
    "La garantía de seriedad tiene una vigencia de 90 días corridos desde la apertura.",
    "Las consultas se reciben por la oficina virtual hasta el 15 de mayo a las 14:00.",
    "La correspondencia debe indicar el folio y la unidad destinataria en el asunto.",
)


def preparar(carpeta=LOCAL_STORAGE_ROOT):
    carpeta.mkdir(exist_ok=True, parents=True)
    path = carpeta / "bases_demo.pdf"
    if not path.exists():
        with fitz.open() as pdf:
            for numero, texto in enumerate(PAGINAS, 1):
                pagina = pdf.new_page()
                pagina.insert_text((50, 80), f"SIMULACIÓN / Bases de licitación     {numero}", fontsize=17)
                pagina.insert_textbox((50, 140, 510, 300), texto, fontsize=14)
            pdf.save(str(path))
    informe = index_documents([path], index_path=carpeta / "demo.sqlite3", ocr_enabled=False)
    if informe["errors"] or informe["missing"]:
        raise RuntimeError(informe)
    return informe


if __name__ == "__main__":
    print(preparar())
