import subprocess
from ensayo_demo import pedir


def test_logs():
    marca = "folio-marca-segura-045"
    assert pedir(8000, marca)[0] == 200
    logs = subprocess.check_output(["docker","compose","logs","api"], stderr=subprocess.STDOUT)
    assert b"POST /consultas" in logs and marca.encode() not in logs
