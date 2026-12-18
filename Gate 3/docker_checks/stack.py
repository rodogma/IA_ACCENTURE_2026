from urllib.request import urlopen


def test_stack():
    with urlopen("http://127.0.0.1:8000/") as r:
        assert "Consulta documental" in r.read().decode()
    with urlopen("http://127.0.0.1:8000/documento") as r:
        assert r.read(4) == b"%PDF"
