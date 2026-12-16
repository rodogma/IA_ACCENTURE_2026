from servicio.esquemas import Respuesta
from servicio.contratos import Fragmento, exigir

MANUAL = [
    {
        "fuente": "manual.pdf",
        "palabras": ("devol", "reembols"),
        "texto": "Tienes 30 dias desde la compra para devolver.",
    },
    {
        "fuente": "manual.pdf",
        "palabras": ("envio", "entrega"),
        "texto": "Los envios tardan 5 dias habiles.",
    },
]

SIN_INFORMACION = "No encuentro esa informacion en el manual."


def recuperar(pregunta):
    """Devuelve los fragmentos del manual que sirven a la pregunta."""
    consulta = pregunta.lower()
    return [
        {"fuente": e["fuente"], "texto": e["texto"]}
        for e in MANUAL
        if any(palabra in consulta for palabra in e["palabras"])
    ]

def construir_prompt(pregunta, fragmentos):
    """Arma el texto que se le entrega al modelo."""
    contexto = "\n".join(f"- {f['texto']}" for f in fragmentos)
    return (
        "Responde solo con el contexto. Si no alcanza, dilo.\n"
        f"Contexto:\n{contexto}\n"
        f"Pregunta: {pregunta}"
    )
class ModeloSimulado:
    """Hace de modelo sin red ni clave: usa la primera linea."""

    def generar(self, prompt):
        _, _, resto = prompt.partition("Contexto:\n")
        contexto, _, _ = resto.partition("\nPregunta:")
        lineas = [
            ln[2:] for ln in contexto.splitlines() if ln[:2] == "- "
        ]
        return lineas[0] if lineas else SIN_INFORMACION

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
