# Sistema de Gestion Documental Inteligente
# Presupuesto de alcance - Bloque 33

FACTOR_NOVEDAD = 1.5
HORAS_DISPONIBLES = 20
RESERVA_PRUEBAS_DOCS = 0.30
MARGEN_IMPREVISTOS = 0.20

CAPAS_OBLIGATORIAS = {"api", "rag", "contenedor"}

funcionalidades = [
    {"id": "RF-01", "horas": 2, "capa": "rag",
     "nombre": "Carga e indexacion de documentos PDF",
     "tipo": "imprescindible", "novedad": False,
     "sistema_real": False},

    {"id": "RF-02", "horas": 1, "capa": "api",
     "nombre": "Busqueda rapida de documentos",
     "tipo": "imprescindible", "novedad": True,
     "sistema_real": False},

    {"id": "RF-03", "horas": 2, "capa": "rag",
     "nombre": "Consultas en lenguaje natural",
     "tipo": "imprescindible", "novedad": False,
     "sistema_real": False},

    {"id": "RF-04", "horas": 1, "capa": "rag",
     "nombre": "Respuestas con fuentes documentales",
     "tipo": "imprescindible", "novedad": False,
     "sistema_real": False},

    {"id": "RF-05", "horas": 2, "capa": "contenedor",
     "nombre": "Ejecucion del sistema mediante Docker",
     "tipo": "imprescindible", "novedad": True,
     "sistema_real": False},

    {"id": "RF-06", "horas": 3, "capa": "otra",
     "nombre": "Clasificacion de documentos",
     "tipo": "deseable", "novedad": False,
     "sistema_real": False},

    {"id": "RF-07", "horas": 10, "capa": "otra",
     "nombre": "Integracion con sistema documental actual",
     "tipo": "fuera de alcance", "novedad": True,
     "sistema_real": True},

    {"id": "RF-08", "horas": 8, "capa": "otra",
     "nombre": "Administracion de usuarios y permisos",
     "tipo": "fuera de alcance", "novedad": True,
     "sistema_real": False},
]


def horas_reales(f):
    return f["horas"] * (
        FACTOR_NOVEDAD if f["novedad"] else 1
    )


def presupuesto():
    neto = (
        1 - RESERVA_PRUEBAS_DOCS
        - MARGEN_IMPREVISTOS
    )
    return round(HORAS_DISPONIBLES * neto, 2)


def recortar(lista):
    limite = presupuesto()
    usado = 0.0
    dentro, fuera = [], []

    orden = sorted(
        lista,
        key=lambda f: (
            f["tipo"] != "imprescindible",
            horas_reales(f),
        ),
    )

    for f in orden:
        h = horas_reales(f)

        if f["sistema_real"]:
            fuera.append(
                (f, "requiere datos o sistemas reales")
            )

        elif f["tipo"] == "fuera de alcance":
            fuera.append(
                (f, "excluido del alcance del proyecto")
            )

        elif usado + h <= limite:
            dentro.append(f)
            usado += h

        else:
            fuera.append(
                (f, "no cabe en el presupuesto")
            )

    return dentro, fuera, usado


def informe(lista):
    pedido = sum(horas_reales(f) for f in lista)
    dentro, fuera, usado = recortar(lista)

    print("=" * 60)
    print("SISTEMA DE GESTION DOCUMENTAL INTELIGENTE")
    print("PRESUPUESTO DE ALCANCE - BLOQUE 33")
    print("=" * 60)

    print(f"Horas disponibles: {HORAS_DISPONIBLES} h")
    print(f"Pedido total: {pedido:.1f} h")
    print(f"Presupuesto de desarrollo: {presupuesto():.1f} h")

    print(
        f"Reserva pruebas y documentacion: "
        f"{HORAS_DISPONIBLES * RESERVA_PRUEBAS_DOCS:.1f} h"
    )

    print(
        f"Margen de imprevistos: "
        f"{HORAS_DISPONIBLES * MARGEN_IMPREVISTOS:.1f} h"
    )

    print(f"\nDENTRO DEL MVP ({usado:.1f} h):")

    for f in dentro:
        print(
            f"  {f['id']} {f['nombre']} "
            f"[{f['capa']}, {horas_reales(f):.1f} h]"
        )

    print("\nFUERA DEL MVP:")

    for f, motivo in fuera:
        print(
            f"  {f['id']} {f['nombre']} -> {motivo}"
        )

    faltantes = CAPAS_OBLIGATORIAS - {
        f["capa"] for f in dentro
    }

    imprescindibles_fuera = [
        f["id"] for f, motivo in fuera
        if f["tipo"] == "imprescindible"
    ]

    if faltantes:
        print(
            "\nATENCION: capas obligatorias sin cubrir:",
            ", ".join(sorted(faltantes)),
        )
    else:
        print(
            "\nLas tres capas obligatorias estan cubiertas."
        )

    if imprescindibles_fuera:
        print(
            "ATENCION: requerimientos imprescindibles fuera:",
            ", ".join(imprescindibles_fuera),
        )
    else:
        print(
            "Todos los requerimientos imprescindibles "
            "estan cubiertos."
        )

    print(
        f"Horas restantes de desarrollo: "
        f"{presupuesto() - usado:.1f} h"
    )

    print("=" * 60)

    if not faltantes and not imprescindibles_fuera:
        print("RESULTADO: MVP DENTRO DEL PRESUPUESTO")
    else:
        print("RESULTADO: REVISAR ALCANCE DEL MVP")

    print("=" * 60)


if __name__ == "__main__":
    informe(funcionalidades)