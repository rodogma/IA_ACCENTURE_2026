import subprocess
import sys
import time

import httpx2

from casos import CASOS, ejecutar_caso

BASE = "http://127.0.0.1:8099"


def docker(*args):
    proceso = subprocess.run(["docker", *args], capture_output=True, text=True, timeout=45)
    if proceso.returncode:
        raise RuntimeError(proceso.stderr.strip() or "Docker no pudo ejecutar el comando")
    return proceso.stdout.strip()


def esperar_salud(cliente):
    for _ in range(40):
        try:
            r = cliente.get("/salud", timeout=1)
            if r.status_code == 200 and r.json().get("estado") == "ok":
                return True
        except (httpx2.RequestError, ValueError):
            pass
        time.sleep(0.5)
    return False


def ejecutar(imagen):
    resultados = []

    def registrar(ok, mensaje):
        resultados.append(ok)
        print(f"{'PASA ' if ok else 'FALLA'} IMG-{len(resultados)} {mensaje}")

    try:
        docker("image", "inspect", "--format", "{{.Id}}", imagen)
    except FileNotFoundError:
        registrar(False, "Docker no disponible. Instala Docker Desktop y abre otra terminal.")
        return False
    except RuntimeError as error:
        registrar(False, f"{imagen}: {error}")
        return False
    registrar(True, f"existe {imagen}")
    contenedor = docker("run", "-d", "--rm", "-p", "127.0.0.1:8099:8000", imagen)
    try:
        with httpx2.Client(base_url=BASE, timeout=10, trust_env=False) as cliente:
            listo = esperar_salud(cliente)
            registrar(listo, "GET /salud")
            uid = docker("exec", contenedor, "id", "-u")
            registrar(uid.isdigit() and int(uid) > 0, f"UID del usuario: {uid}")
            revision = """
import os, pathlib, re
archivos = any(p.name == '.git' or p.name.startswith('.env')
               or p.suffix in ('.pem', '.key') for p in pathlib.Path('/app').rglob('*'))
claves = any(re.search(r'API_KEY|TOKEN|SECRET|PASSWORD', k, re.I) for k in os.environ)
print('limpio' if not archivos and not claves else 'revisar')
"""
            estado = docker("exec", contenedor, "python", "-c", revision)
            registrar(estado == "limpio", "archivos sensibles y variables de claves")
            fallos = []
            for caso in CASOS:
                try:
                    if not listo or not ejecutar_caso(cliente, caso)[0]:
                        fallos.append(caso["id"])
                except httpx2.RequestError:
                    fallos.append(caso["id"])
            registrar(bool(CASOS) and not fallos,
                      f"{len(CASOS)-len(fallos)} de {len(CASOS)} casos. Fallos: {fallos}")
        formato = "{{if .State.Health}}{{.State.Health.Status}}{{else}}sin healthcheck{{end}}"
        for _ in range(20):
            salud = docker("inspect", "-f", formato, contenedor)
            if salud != "starting":
                break
            time.sleep(1)
        registrar(salud == "healthy", f"estado de salud: {salud}")
    finally:
        if docker("ps", "-aq", "--filter", f"id={contenedor}"):
            docker("rm", "-f", contenedor)
    print(f"{sum(resultados)} de 6 comprobaciones cumplidas")
    return len(resultados) == 6 and all(resultados)


if __name__ == "__main__":
    try:
        imagen = sys.argv[1] if len(sys.argv) > 1 else "asistente-soporte/api:0.3"
        sys.exit(0 if ejecutar(imagen) else 1)
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        sys.exit(f"Error de Docker: {error}")
