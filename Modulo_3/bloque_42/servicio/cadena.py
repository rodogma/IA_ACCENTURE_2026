from servicio.esquemas import Respuesta
from servicio.contratos import Fragmento, exigir
import unicodedata

MANUAL = [
    {
        "fuente": "manual.pdf",
        "palabras": ("devol", "reembols"),
        "texto": "Tienes 30 dias desde la compra para devolver.",
    },
    {
        "fuente": "manual.pdf",
        "palabras": ("envio", "entrega","envío","despach"),
        "texto": "Los envios tardan 5 dias habiles.",
    },
]

SIN_INFORMACION = "No encuentro esa informacion en el manual."

INSTRUCCION = "Responde solo con el contexto. Si no alcanza, dilo."

def sin_tildes(texto):
    """Quita las tildes, escritas como letra o como signo suelto."""
    descompuesto = unicodedata.normalize("NFD", texto)
    return "".join(
        c for c in descompuesto if not unicodedata.combining(c)
    )

def recuperar(pregunta):
    """Devuelve los fragmentos del manual que sirven a la pregunta."""
    consulta = sin_tildes(pregunta.lower())
    return [
        {"fuente": e["fuente"], "texto": e["texto"]}
        for e in MANUAL
        if any(sin_tildes(p) in consulta for p in e["palabras"])
    ]

def construir_prompt(pregunta, fragmentos):
    contexto = "\n".join(f"- {f['texto']}" for f in fragmentos)
    return (
        f"{INSTRUCCION}\n"
        f"Contexto:\n{contexto}\n"
        f"Pregunta: {pregunta}"
    )
class ModeloSimulado:
    """Modelo sin red ni clave: usa la primera linea, o todas
    si la instruccion pide "todo el contexto"."""

    def generar(self, prompt):
        instruccion, _, resto = prompt.partition("Contexto:\n")
        contexto, _, _ = resto.partition("\nPregunta:")
        lineas = [
            ln[2:] for ln in contexto.splitlines() if ln[:2] == "- "
        ]
        if not lineas:
            return SIN_INFORMACION
        if "todo el contexto" in instruccion:
            return " ".join(lineas)
        return lineas[0]

def empaquetar(texto, fragmentos):
    """Devuelve el texto y los documentos, sin repetir."""
    fuentes = []
    for fragmento in fragmentos:
        if fragmento["fuente"] not in fuentes:
            fuentes.append(fragmento["fuente"])

    return Respuesta(**{"respuesta": texto, "fuentes": fuentes})


def ejecutar(pregunta, modelo=None):
	modelo = modelo or ModeloSimulado()
	fragmentos = recuperar(pregunta)
	exigir(list[Fragmento], fragmentos, "recuperar")
	prompt = construir_prompt(pregunta, fragmentos)
	texto = modelo.generar(prompt)
	exigir(str, texto, "generar")
	return empaquetar(texto, fragmentos)
