from pathlib import Path


def test_decisiones():
    filas = [l for l in Path("docs/decisiones.md").read_text(encoding="utf8").splitlines() if l.startswith("| D-")]
    assert len(filas) >= 5
    assert all(len(f.split("|")) == 7 and len(f.split("|")[-2].strip()) >= 15 for f in filas)
