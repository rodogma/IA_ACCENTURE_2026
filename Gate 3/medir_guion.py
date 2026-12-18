import re
import sys
import subprocess
from pathlib import Path
from pptx import Presentation
from ensayo_demo import PASOS, tiempo


def revisar(texto, cantidad):
    partes = re.split(r"^## \d+\. (.+?) \((\d+) min\)\s*$", texto.split("## Diapositivas")[0], flags=re.M)
    bloques = list(zip(partes[1::3], partes[2::3], partes[3::3]))
    docs = "".join(Path("docs/"+x+".md").read_text(encoding="utf8") for x in ("decisiones","matriz_riesgos"))
    ppt = Presentation("docs/presentacion.pptx")
    return {
        "orden": [b[0] for b in bloques] == ["Problema","Arquitectura","Riesgos y límites","Demo","Cierre"],
        "tiempo": [b[1] for b in bloques] == ["1","2","2","2","1"],
        "ritmo": all(len(s.split()) <= 130*int(m) for _,m,s in bloques),
        "referencias": all(i in docs for i in re.findall(r"\b[DR]-\d\d\b",texto)),
        "riesgos": all(i in texto for i in ("R-01","R-02","R-03")),
        "cifras": cantidad > 0 and re.findall(r"(\d+) pruebas",texto) == [str(cantidad)],
        "diapositivas": 1 <= len(ppt.slides) == len(re.findall(r"^\| \d+ \|",texto,re.M)) <= 8,
        "demo": re.findall(r"^\| (P-\d+) \|",texto,re.M) == [p[0] for p in PASOS] and tiempo(0) <= 120,
        "tecnologías": all(x in texto for x in ("FastAPI","SQLite","PyMuPDF")),
        "pendientes": not re.search(r"TODO|TBD|AIza[\w-]{35}",texto),
    }


if __name__ == "__main__":
    r = subprocess.run([sys.executable,"-m","pytest","-q"], capture_output=True, text=True, encoding="utf8", errors="replace")
    n = re.search(r"(\d+) passed",r.stdout)
    reglas = revisar(Path("docs/defensa.md").read_text(encoding="utf8"), int(n[1]) if n and not r.returncode else 0)
    for nombre, ok in reglas.items():
        print("PASA" if ok else "FALLA",nombre)
    print(f"{sum(reglas.values())} de {len(reglas)} comprobaciones cumplidas")
    sys.exit(not all(reglas.values()))
