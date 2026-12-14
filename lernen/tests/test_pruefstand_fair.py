"""Prüfstand des Forschungs-Bots, Stufe 2 (seit 14.12.2026): Jede Idee wird zusätzlich auf je 8 Zufallslisten aus dem
damaligen S&P 500 gerechnet. Diese Tests prüfen das Urteil, das Gesamturteil und den Ablauf mit einem erfundenen Bot –
ohne echte Kursdaten."""
import os
import sys
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

FORSCHUNG = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "forschung")
sys.path.insert(0, FORSCHUNG)
sys.path.insert(0, os.path.join(FORSCHUNG, "ideen"))
import bot_ehrliche_aktienliste as EHRLICH  # noqa: E402
import pruefstand as P  # noqa: E402

VONS = [von for von, _ in P.R.ZEITRAEUME.values()]


def kz(rendite, rueckgang=15.0):
    return {"rendite": float(rendite), "rueckgang": float(rueckgang)}


def listen_ergebnis(renditen, rueckgang=15.0):
    """Dieselben Werte je fairer Liste in allen drei Zeiträumen."""
    return {v: [kz(r, rueckgang) for r in renditen] for v in VONS}


BASIS = [5, 6, 7, 8, 9, 10, 11, 12]


def test_urteil_fair_besser_in_6_von_8_listen():
    idee = listen_ergebnis([5.5, 6.5, 7.5, 8.5, 9.5, 10.5, 10.8, 11.9])  # 6 besser, 2 schlechter
    text, je = P.urteil_fair(listen_ergebnis(BASIS), idee)
    assert text == "besser"
    assert all(j["besser"] == 6 and j["listen"] == 8 and j["plus"] > 0 for j in je.values())


def test_urteil_fair_nur_5_von_8_reicht_nicht():
    idee = listen_ergebnis([5.5, 6.5, 7.5, 8.5, 9.5, 10.5, 10.8, 11.9])
    idee[VONS[1]] = [kz(r) for r in [5.5, 6.5, 7.5, 8.5, 9.5, 9.9, 10.8, 11.9]]  # im 2. Zeitraum nur 5 von 8
    assert P.urteil_fair(listen_ergebnis(BASIS), idee)[0] == "nicht besser"


def test_urteil_fair_zu_viel_rueckgang():
    idee = listen_ergebnis([r + 1 for r in BASIS], rueckgang=16.5)  # überall mehr Rendite, aber 1,5 Punkte tiefer
    text, je = P.urteil_fair(listen_ergebnis(BASIS), idee)
    assert text == "nicht besser"
    assert je[VONS[0]]["tiefer"] == pytest.approx(1.5)


def test_urteil_fair_mit_gegenprobe():
    basis, idee = listen_ergebnis(BASIS), listen_ergebnis([r + 1 for r in BASIS])  # Mitte 9,5 statt 8,5
    zufall = [listen_ergebnis([r + 0.3 * s for r in BASIS]) for s in range(6)]   # beste Mitte 8,5 + 1,5 = 10,0
    assert P.urteil_fair(basis, idee, zufall)[0] == "besser, aber nicht besser als Zufall"
    zufall = [listen_ergebnis([r + 0.1 * s for r in BASIS]) for s in range(6)]   # beste Mitte 9,0
    text, je = P.urteil_fair(basis, idee, zufall)
    assert text == "besser, auch besser als Zufall"
    assert je[VONS[2]]["zufall_beste"] == pytest.approx(9.0)


def test_gesamt_braucht_beide_stufen():
    gut, fair_gut = "überall besser, auch besser als Zufall", {"urteil": "besser, auch besser als Zufall"}
    assert P.gesamt(gut, fair_gut) == ("überall besser, auch besser als Zufall · faire Listen: "
                                       "besser, auch besser als Zufall", True)
    assert not P.gesamt(gut, {"urteil": "besser, aber nicht besser als Zufall"})[1]
    assert not P.gesamt(gut, {"urteil": "nicht gerechnet (--ohne-fair)"})[1]
    assert not P.gesamt("überall besser, aber nicht besser als Zufall", fair_gut)[1]
    assert not P.gesamt("nicht überall besser", fair_gut)[1]
    assert P.gesamt("überall besser", {"urteil": "besser"})[1]  # Ideen ohne Gegenprobe (z. B. Verkaufsregeln)


@pytest.fixture
def kunst_bot(monkeypatch):
    """Erfundener Bot: Rendite = Zahl der Aktien, +1 mit der „Idee“ (MIT_SHORT an), +0,5 mit der „Gegenprobe“
    (MARKTFILTER aus). Als Schalter dienen echte Konstanten des Bots, denn nur die setzt importlib.reload zurück.
    Zählt die Aufrufe."""
    aufrufe = []

    def jetziger_bot(cache, tickers, sektor_von, von, bis, laeufe):
        aufrufe.append((von, tuple(tickers)))
        r = len(tickers) + (1.0 if P.R.sw.MIT_SHORT else 0.0) + (0.0 if P.R.sw.MARKTFILTER else 0.5)
        return kz(r, 10.0)
    monkeypatch.setattr(P.R, "jetziger_bot", jetziger_bot)
    return aufrufe


def test_lauf_rechnet_wie_bisher_und_setzt_den_bot_zurueck(kunst_bot):
    basis = P.lauf("cache", ["A", "B"], {}, 1)
    assert basis == {v: kz(2, 10.0) for v in VONS}
    idee = P.lauf("cache", ["A", "B"], {}, 1, lambda sw: setattr(sw, "MIT_SHORT", True))
    assert idee == {v: kz(3, 10.0) for v in VONS}
    assert P.R.sw.MIT_SHORT is False  # nach dem Lauf wieder der unveränderte Bot
    erg = P.lauf_listen("cache", {v: [["A"], ["A", "B", "C"]] for v in VONS}, {}, 1)
    assert erg == {v: [kz(1, 10.0), kz(3, 10.0)] for v in VONS}


def test_pruefe_fair_gegenprobe_nur_wenn_noetig(kunst_bot, monkeypatch):
    listen = {v: [[f"T{i}" for i in range(k)] for k in range(3, 11)] for v in VONS}  # 8 Listen
    monkeypatch.setattr(P, "faire_listen", lambda cache, n: listen)
    a = SimpleNamespace(cache="cache", laeufe=1)
    gegen = []

    def gegenprobe(sw, seed):
        gegen.append(seed)
        sw.MARKTFILTER = False
    fair = P.pruefe_fair(a, 24, {}, lambda sw: setattr(sw, "MIT_SHORT", True), gegenprobe)
    assert fair["urteil"] == "besser, auch besser als Zufall"
    assert gegen == list(range(P.ZUFALL_LAEUFE)) and len(fair["zufall"]) == P.ZUFALL_LAEUFE
    assert len(kunst_bot) == (2 + P.ZUFALL_LAEUFE) * 3 * 8

    gegen.clear()
    fair = P.pruefe_fair(a, 24, {}, lambda sw: None, gegenprobe)  # Idee ändert nichts: schon ohne Gegenprobe raus
    assert fair["urteil"] == "nicht besser" and fair["zufall"] == [] and gegen == []


def test_pruefe_fair_fehler_bricht_nicht_ab(monkeypatch):
    def kaputt(cache, n):
        raise RuntimeError("keine Liste")
    monkeypatch.setattr(P, "faire_listen", kaputt)
    fair = P.pruefe_fair(SimpleNamespace(cache="cache", laeufe=1), 24, {}, lambda sw: None)
    assert fair == {"urteil": "nicht gerechnet (RuntimeError: keine Liste)"}
    assert not P.gesamt("überall besser, auch besser als Zufall", fair)[1]


def test_faire_listen_sind_die_listen_vom_ehrlichen_check(monkeypatch):
    tage = pd.bdate_range("2009-06-01", "2022-06-30")
    monkeypatch.setattr(P.ROT, "tabellen", lambda cache: {"tage": tage, "wechsel": {}})
    kand = [f"A{i:02d}" for i in range(60)]
    monkeypatch.setattr(EHRLICH, "_kandidaten", lambda ROT, T, i: kand)
    listen = P.faire_listen("cache", 24)
    assert list(listen) == VONS and listen == P.faire_listen("cache", 24)  # fester Zufall: immer dieselben Listen
    for von, je in listen.items():
        i = int(tage.searchsorted(pd.Timestamp(von))) - 1
        assert tage[i] < pd.Timestamp(von) <= tage[i + 1]  # gezogen am Abend vor dem Start
        erwartet = [sorted(np.random.default_rng([z, tage[i].year]).choice(kand, 24, replace=False))
                    for z in range(EHRLICH.ZIEHUNGEN)]  # Formel aus bot_ehrliche_aktienliste.pruefen
        assert je == [[str(t) for t in liste] for liste in erwartet]
        assert len(je) == 8 and all(len(set(liste)) == 24 for liste in je)


def test_markdown_zeigt_beide_stufen():
    basis, idee = listen_ergebnis(BASIS), listen_ergebnis([r + 1 for r in BASIS])
    text, je = P.urteil_fair(basis, idee)
    fair = {"urteil": text, "je": je, "aktien_je_liste": 24, "basis": basis, "idee": idee, "zufall": []}
    w = {v: kz(10) for v in VONS}
    gesamt, besteht = P.gesamt("überall besser", fair)
    md = P.markdown("probe", SimpleNamespace(NAME="Probe-Idee"), w, w, [], gesamt, {v: 0.0 for v in VONS}, fair, besteht)
    assert "**Gesamt: beide Stufen bestanden" in md
    assert "## Stufe 1: heutige Watchlist" in md and "## Stufe 2: zufällige Aktienlisten" in md
    assert "| Listen mit mehr Rendite | 8 von 8 | 8 von 8 | 8 von 8 |" in md
    assert "| Unterschied je Liste (Mitte) | +1,0 Pkt | +1,0 Pkt | +1,0 Pkt |" in md
    ohne = P.markdown("probe", SimpleNamespace(NAME="Probe-Idee"), w, w, [], "nicht überall besser",
                      {v: 0.0 for v in VONS})
    assert "Stufe" not in ohne  # eigene Prüfabläufe ohne Stufe 2 sehen aus wie bisher
