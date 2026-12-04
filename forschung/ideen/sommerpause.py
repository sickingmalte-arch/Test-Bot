"""Freitags-Forschung 04.12.2026: „Sell in May and go away“ (Halloween-Effekt) als Sommerpause für den Bot."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import absicherung_hilfe as A  # noqa: E402

NAME = "Sommerpause: keine neuen Käufe von Mai bis Oktober („Sell in May“)"
QUELLE = ("Bouman & Jacobsen (2002), „The Halloween Indicator, ‚Sell in May and Go Away‘: Another Puzzle“, American "
          "Economic Review 92(5): Aktien bringen von November bis April deutlich mehr als von Mai bis Oktober (in 36 von "
          "37 Ländern). Mit neueren Daten bestätigt von Andrade, Chhaochharia & Fuerst (2013), für die USA bezweifelt von "
          "Maberly & Pierce (2004).")
BESCHREIBUNG = ("Der Bot kauft nur noch von November bis April. Kauf-Signale, deren Kauf (zur Eröffnung am nächsten "
                "Börsentag) in die Monate Mai bis Oktober fiele, werden ausgelassen. Offene Positionen laufen normal mit "
                "Stop, Ziel und Zeitstopp weiter. Der Marktfilter (Nasdaq-100 über der 200-Tage-Linie) bleibt wie heute. "
                "Gegenprobe: dieselbe Zahl zusätzlicher Pausentage in gleich langen Blöcken an zufälligen Stellen.")
VERMUTUNG = ("Wenn Aktien im Sommerhalbjahr schwächer laufen, sind auch die Swing-Trades des Bots von Mai bis Oktober "
             "schlechter. Ohne sie ist der Bot in allen drei Zeiträumen besser als heute und besser als zufällige "
             "Kaufpausen gleicher Länge.")
WIDERLEGT_WENN = ("In einem Zeitraum weniger Rendite oder mehr als 1 Punkt mehr Rückgang als der jetzige Bot, oder in "
                  "einem Zeitraum nicht besser als die beste von 6 Gegenproben.")
VARIANTEN = "1, vor dem Rechnen festgelegt: Mai bis Oktober wie in der Studie, keine weiteren Monats-Varianten."
SOMMER = (5, 6, 7, 8, 9, 10)  # Mai bis Oktober


def sommer(index):
    """True an Ampel-Tagen, deren Kauf in Mai bis Oktober fiele. Die Ampel vom Tag d gilt für das Signal am nächsten
    Börsentag, gekauft wird am Börsentag danach, also zwei Börsentage später. Der Kalender ist vorher bekannt, deshalb
    gibt es keinen Blick in die Zukunft."""
    return np.isin((pd.DatetimeIndex(index) + pd.offsets.BDay(2)).month, SOMMER)


def anpassen(sw, seed=None):
    """Macht die Ampel zusätzlich rot, wenn der Kauf in den Sommer fiele (mit seed: gleich viele Tage zufällig)."""
    original = sw.markt_trend

    def neu(markt_df):
        t = original(markt_df)
        if t is None:
            return t
        werte = t.to_numpy(dtype=float).copy()
        gruen = np.flatnonzero(werte == 1)  # nur Tage, an denen der Bot heute kaufen dürfte
        extra = sommer(t.index)[gruen]
        if seed is not None:
            extra = A.zufalls_tage(extra, seed)
        werte[gruen[extra]] = 0.0
        return pd.Series(werte, index=t.index)
    sw.markt_trend = neu


def gegenprobe(sw, seed):
    anpassen(sw, seed)
