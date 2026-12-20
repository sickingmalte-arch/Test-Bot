"""Forschung 18.12.2026 (Forschungs-Bot, Freitags-Idee): Saison je Aktie – kein Kauf in Kalendermonaten, in denen
die Aktie in den Vorjahren meist schwächer lief als in ihren übrigen Monaten (Heston & Sadka 2008)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import skill_hilfe as H  # noqa: E402

JAHRE_MAX = 10  # höchstens so viele Vorjahre
JAHRE_MIN = 3   # mindestens so viele Vorjahre mit diesem Monat, sonst bleibt das Signal

NAME = "Saison je Aktie: nicht kaufen in Monaten, in denen die Aktie früher meist schwächer lief"
QUELLE = ("Heston & Sadka (2008), „Seasonality in the Cross-Section of Stock Returns“, Journal of Financial Economics "
          "87(2), 418–445: Aktien, die in einem Kalendermonat gut liefen, laufen im selben Monat der Folgejahre wieder "
          "besser als andere – nachweisbar bis zu 20 Jahre zurück, nicht erklärt durch Quartalszahlen, Dividenden, Größe "
          "oder Branche (US-Aktien 1963–2002). Später auch international (Heston & Sadka 2010) und bei vielen Anomalien "
          "(Keloharju, Linnainmaa & Nyberg 2016, Journal of Finance), die aber auf saisonale Gegenbewegungen in den "
          "übrigen Monaten hinweisen.")
BESCHREIBUNG = ("Wie der Bot, aber ein Kauf-Signal fällt weg, wenn die Aktie im selben Kalendermonat der Vorjahre "
                f"(höchstens {JAHRE_MAX}, mindestens {JAHRE_MIN}; nur ganze Monate aus Jahren vor dem Signaljahr, am "
                "Abend des Signaltags also bekannt) im Mittel weniger Rendite hatte als in ihren übrigen Monaten "
                "derselben Jahre. Mit weniger Vorjahren bleibt das Signal. Stop, Ziel, Größe und alle übrigen Regeln "
                "bleiben gleich. Gegenprobe: je Aktie gleich viele Signale weglassen, aber zufällig.")
VERMUTUNG = ("Kauf-Signale in Monaten, in denen die Aktie früher meist schwächer lief, laufen schlechter; ohne sie ist der "
             "Bot in allen drei Zeiträumen besser als heute und als zufälliges Weglassen gleich vieler Signale – auf der "
             "Watchlist und auf den fairen Listen aus dem damaligen S&P 500.")
WIDERLEGT_WENN = ("Stufe 1 (Watchlist): in einem Zeitraum weniger Rendite oder mehr als 1 Punkt mehr Rückgang als der "
                  "jetzige Bot, oder nicht besser als die beste von 6 Gegenproben. Stufe 2 (8 faire Listen je Zeitraum): "
                  "in einem Zeitraum im Mittel nicht mehr Rendite, in weniger als 6 von 8 Listen besser, im Mittel mehr "
                  "als 1 Punkt mehr Rückgang oder nicht über jeder Gegenprobe.")
VARIANTEN = (f"1, vor dem Rechnen festgelegt: bis zu {JAHRE_MAX} Vorjahre, mindestens {JAHRE_MIN}, Vergleich mit den "
             "übrigen Monaten derselben Jahre – keine weiteren Fenster oder Schwellen. Die Kurse beginnen 2007: 2010 gibt "
             "es höchstens 3 Vorjahre (im Januar nur 2), dort greift die Regel seltener.")


def monats_renditen(d):
    """Rendite je Kalendermonat aus den Schlusskursen als Tabelle (Zeilen: Jahr, Spalten: Monat 1–12). NaN, wenn der
    Schlusskurs des Vormonats fehlt (erster Monat, Lücken)."""
    idx = pd.DatetimeIndex(d["idx"])
    c = np.asarray(d["C"], dtype=float)
    ok = np.isfinite(c)
    nr = idx.year.to_numpy()[ok] * 12 + idx.month.to_numpy()[ok] - 1
    ende = pd.Series(c[ok]).groupby(nr).last()
    r = ende.to_numpy() / ende.reindex(ende.index - 1).to_numpy() - 1
    tab = pd.DataFrame({"jahr": ende.index // 12, "monat": ende.index % 12 + 1, "r": r}).dropna()
    return tab.pivot(index="jahr", columns="monat", values="r")


def schwacher_monat(d):
    """True an Tagen, deren Kalendermonat für diese Aktie in den Vorjahren im Mittel schwächer war als ihre übrigen
    Monate derselben Jahre. Nur Jahre vor dem Signaljahr – kein Blick in die Zukunft. Einmal je Aktie gerechnet."""
    if "_saison_schwach" not in d:
        tab = monats_renditen(d)
        idx = pd.DatetimeIndex(d["idx"])
        jahre, monate = idx.year.to_numpy(), idx.month.to_numpy()
        urteil = {}
        for j, m in set(zip(jahre.tolist(), monate.tolist())):
            frueher = tab[(tab.index < j) & (tab.index >= j - JAHRE_MAX)]
            gleich = frueher[m].dropna().to_numpy() if m in frueher.columns else np.array([])
            uebrig = frueher.drop(columns=[m], errors="ignore").to_numpy().ravel()
            uebrig = uebrig[np.isfinite(uebrig)]
            urteil[(j, m)] = bool(len(gleich) >= JAHRE_MIN and len(uebrig) and gleich.mean() < uebrig.mean())
        d["_saison_schwach"] = np.array([urteil[(j, m)] for j, m in zip(jahre.tolist(), monate.tolist())], dtype=bool)
    return d["_saison_schwach"]


def _weg(sw):
    def weg(ticker, d, key, feuert, stop, ziel):
        if sw.STRATEGIEN[key]["richtung"] < 0:
            return np.zeros(len(feuert), dtype=bool)  # Shorts (beim Bot aus) bleiben unberührt
        return schwacher_monat(d)
    return weg


def anpassen(sw):
    H.filtern(sw, _weg(sw))


def gegenprobe(sw, seed):
    H.filtern(sw, _weg(sw), zufall_seed=seed)
