"""Forschung 11.12.2026 (Forschungs-Bot, Freitags-Idee): Ruhe vor dem Ausbruch – Kauf-Signale nur, wenn die
Tagesschwankung zuletzt kleiner geworden ist (Spannen-Kontraktion nach Toby Crabel)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import skill_hilfe as H  # noqa: E402

NAME = "Ruhe vor dem Ausbruch: nur kaufen, wenn die Tagesspanne zuletzt kleiner war"
QUELLE = ("Toby Crabel (1990), „Day Trading with Short Term Price Patterns and Opening Range Breakout“: Märkte wechseln "
          "zwischen ruhigen Phasen (enge Tagesspannen) und Ausbrüchen (weite Spannen); nach einer ruhigen Phase folgt "
          "eher eine große Bewegung. Auch Grundlage von Mustern wie NR7 und der „Volatility Contraction“ (Minervini). "
          "Belege für Aktien sind dünn (ein Rückblick auf 1.201 Aktien 1990–2013 fand kaum einen Vorteil).")
BESCHREIBUNG = ("Wie der Bot, aber ein Kauf-Signal fällt weg, wenn die mittlere Tagesspanne (Hoch minus Tief) der letzten "
                "5 Börsentage nicht kleiner ist als die der letzten 20 Börsentage – jeweils bis einschließlich Signaltag, "
                "am Abend bekannt. Stop, Ziel, Größe und alle übrigen Regeln bleiben gleich. Gegenprobe: je Aktie gleich "
                "viele Signale weglassen, aber zufällig.")
VERMUTUNG = ("Kauf-Signale nach einer ruhigen Phase laufen besser, weil danach eher ein Ausbruch folgt; ohne die Signale "
             "in unruhigen Phasen ist der Bot in allen drei Zeiträumen besser als heute und als zufälliges Weglassen "
             "gleich vieler Signale.")
WIDERLEGT_WENN = ("In einem Zeitraum weniger Rendite oder mehr als 1 Punkt mehr Rückgang als der jetzige Bot, oder in "
                  "einem Zeitraum nicht besser als die beste von 6 Gegenproben.")
VARIANTEN = "1, vor dem Rechnen festgelegt: 5 gegen 20 Tage, keine weiteren Fenster."


def unruhig(d):
    """True an Tagen, an denen die mittlere Spanne der letzten 5 Tage nicht unter der der letzten 20 liegt.
    Zu wenig Vorlauf: False (das Signal bleibt)."""
    spanne = pd.Series(np.asarray(d["H"], dtype=float) - np.asarray(d["L"], dtype=float))
    kurz, lang = spanne.rolling(5).mean().to_numpy(), spanne.rolling(20).mean().to_numpy()
    with np.errstate(invalid="ignore"):
        return np.nan_to_num(kurz >= lang, nan=False) & np.isfinite(lang)


def weg(ticker, d, key, feuert, stop, ziel):
    return unruhig(d)


def anpassen(sw):
    H.filtern(sw, weg)


def gegenprobe(sw, seed):
    H.filtern(sw, weg, zufall_seed=seed)
