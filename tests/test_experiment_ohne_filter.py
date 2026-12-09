"""Experimentier-Depot ohne Marktfilter (Wunsch des Besitzers vom 09.12.2026): Der Schalter MARKTFILTER ist im Bot an,
nur das Experimentier-Depot schaltet ihn aus. Wechselt die Idee, legt der Lauf das alte Depot ins Archiv und beginnt
ein frisches – ohne Netz, mit ausgedachten Dateien."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "forschung"))
import experiment as E  # noqa: E402
import hilfe  # noqa: E402


def test_marktfilter_schalter():
    sw = hilfe.bot()
    assert sw.MARKTFILTER is True and hilfe.einstellungen().marktfilter
    sw.MARKTFILTER = False
    try:
        assert not hilfe.einstellungen().marktfilter
    finally:
        sw.MARKTFILTER = True


def test_neue_idee_archiviert_altes_depot(tmp_path, monkeypatch):
    monkeypatch.setattr(E, "HIER", str(tmp_path))
    depot = tmp_path / "experiment_depot.json"
    depot.write_text(json.dumps({"bis": "2026-12-08", "depotwert": 9864.8}), encoding="utf-8")
    idee = {"name": "Ohne Marktfilter"}
    archiv = E.neue_idee(str(depot), idee)
    assert not depot.exists()
    alt = json.loads(pathlib.Path(archiv).read_text(encoding="utf-8"))
    assert pathlib.Path(archiv).name == "bis_2026-12-08.json" and alt["experiment"] == E.ALTE_IDEE
    depot.write_text(json.dumps({"bis": "2026-12-09"}), encoding="utf-8")  # der Bot legt ein frisches Depot an
    E.idee_merken(str(depot), idee)
    assert E.neue_idee(str(depot), idee) is None and depot.exists()  # gleiche Idee: nichts archivieren
    assert E.neue_idee(str(tmp_path / "fehlt.json"), idee) is None
