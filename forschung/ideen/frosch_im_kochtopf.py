"""Forschung 25.12.2026 (Forschungs-Bot, Freitags-Idee): Frosch im Kochtopf – nur kaufen, wenn die Aktie im letzten
Jahr (ohne den letzten Monat) an mehr Tagen stieg als fiel (Da, Gurun & Warachka 2014)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import skill_hilfe as H  # noqa: E402

FENSTER = 252   # etwa 12 Monate Handelstage
LUECKE = 21     # den letzten Monat auslassen, wie im Aufsatz (Fenster: Handelstage t−252 bis t−21)
MIN_TAGE = 200  # so viele Tagesrenditen mindestens im Fenster, sonst bleibt das Signal

NAME = "Frosch im Kochtopf: nur kaufen, wenn die Aktie im letzten Jahr an mehr Tagen stieg als fiel"
QUELLE = ("Da, Gurun & Warachka (2014), „Frog in the Pan: Continuous Information and Momentum“, Review of Financial "
          "Studies 27(7), 2171–2218: Anleger reagieren zu schwach auf Nachrichten, die in vielen kleinen Schritten "
          "kommen, und stark auf wenige große Sprünge. Momentum hält deshalb bei stetigen Kursverläufen länger an "
          "(US-Aktien, 6 Monate danach: +5,94 % bei stetigen, −2,07 % bei sprunghaften Verläufen). Maß: "
          "Informations-Diskretheit ID = Vorzeichen der Rendite × (Anteil Minus-Tage − Anteil Plus-Tage) über 12 Monate "
          "ohne den letzten. Später auch außerhalb der USA bestätigt.")
BESCHREIBUNG = ("Wie der Bot, aber ein Kauf-Signal fällt weg, wenn die Aktie in den Handelstagen t−252 bis t−21 (12 Monate "
                "ohne den letzten, wie im Aufsatz) an mehr Tagen gefallen als gestiegen ist (Schlusskurs gegen Vortag). "
                "Für Kauf-Signale ist das genau die Regel aus dem Aufsatz: Bei Gewinnern fallen die sprunghaften weg "
                "(Anstieg in wenigen großen Sprüngen, hohe ID), bei Verlierern die stetig fallenden (niedrige ID – der "
                f"Rückgang läuft laut Aufsatz weiter). Mit weniger als {MIN_TAGE} Tagesrenditen im Fenster bleibt das "
                "Signal. Stop, Ziel, Größe und alle übrigen Regeln bleiben gleich. Gegenprobe: je Aktie gleich viele "
                "Signale weglassen, aber zufällig.")
VERMUTUNG = ("Kauf-Signale bei Aktien, die im letzten Jahr (ohne den letzten Monat) an mehr Tagen fielen als stiegen, "
             "laufen schlechter; ohne sie ist der Bot in allen drei Zeiträumen besser als heute und als zufälliges "
             "Weglassen gleich vieler Signale – auf der Watchlist und auf den fairen Listen aus dem damaligen S&P 500.")
WIDERLEGT_WENN = ("Stufe 1 (Watchlist): in einem Zeitraum weniger Rendite oder mehr als 1 Punkt mehr Rückgang als der "
                  "jetzige Bot, oder nicht besser als die beste von 6 Gegenproben. Stufe 2 (8 faire Listen je Zeitraum): "
                  "in einem Zeitraum im Mittel nicht mehr Rendite, in weniger als 6 von 8 Listen besser, im Mittel mehr "
                  "als 1 Punkt mehr Rückgang oder nicht über jeder Gegenprobe.")
VARIANTEN = (f"1, vor dem Rechnen festgelegt: Fenster wie im Aufsatz (Handelstage t−{FENSTER} bis t−{LUECKE}), "
             f"mindestens {MIN_TAGE} Tagesrenditen, Schwelle „mehr Minus- als Plus-Tage“ – keine weiteren Fenster oder "
             "Schwellen.")


def mehr_minus_tage(d):
    """True an Tagen t, an denen die Aktie in den Handelstagen t−252 bis t−21 an mehr Tagen fiel als stieg. Nur Kurse
    bis zum Signaltag – kein Blick in die Zukunft. Einmal je Aktie gerechnet."""
    if "_frosch_minus" not in d:
        c = np.asarray(d["C"], dtype=float)
        n = len(c)
        r = np.full(n, np.nan)
        with np.errstate(divide="ignore", invalid="ignore"):
            r[1:] = c[1:] / c[:-1] - 1
            plus, minus = r > 0, r < 0
        # Summen über r[a..b] aus kumulierten Zählern (zaehler[k] = Anzahl unter r[0..k-1])
        kum = {name: np.concatenate([[0], np.cumsum(x)]) for name, x in
               (("plus", plus), ("minus", minus), ("gueltig", np.isfinite(r)))}
        t = np.arange(n)
        a, b = t - FENSTER + 1, t - LUECKE
        ok = a >= 0
        a, b = np.clip(a, 0, None), np.clip(b, 0, None)
        zahl = {name: kum[name][b + 1] - kum[name][a] for name in kum}
        d["_frosch_minus"] = ok & (zahl["gueltig"] >= MIN_TAGE) & (zahl["minus"] > zahl["plus"])
    return d["_frosch_minus"]


def _weg(sw):
    def weg(ticker, d, key, feuert, stop, ziel):
        if sw.STRATEGIEN[key]["richtung"] < 0:
            return np.zeros(len(feuert), dtype=bool)  # Shorts (beim Bot aus) bleiben unberührt
        return mehr_minus_tage(d)
    return weg


def anpassen(sw):
    H.filtern(sw, _weg(sw))


def gegenprobe(sw, seed):
    H.filtern(sw, _weg(sw), zufall_seed=seed)
