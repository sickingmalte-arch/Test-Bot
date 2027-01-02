"""Forschung 01.01.2027 (Forschungs-Bot, Freitags-Idee): Dividenden-Monat – Dividendenzahler nur in Monaten kaufen, in
denen nach ihrem bisherigen Rhythmus eine Ausschüttung zu erwarten ist (Hartzmark & Solomon 2013)."""
import os
import sys

import numpy as np
import pandas as pd

FORSCHUNG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, FORSCHUNG)
LERNEN = os.path.join(os.path.dirname(FORSCHUNG), "lernen")
if LERNEN not in sys.path:
    sys.path.append(LERNEN)
import skill_hilfe as H  # noqa: E402
import daten as D  # noqa: E402  (derselbe Baustein wie im Prüfstand: lernen/daten.py)

ABSTAENDE = (3, 6, 9, 12)  # Monate zurück wie bei Hartzmark & Solomon
EX_SCHWELLE = 1e-4         # Ex-Tag: Verhältnis bereinigt/unbereinigt steigt um mehr als 0,01 % zum Vortag
ZAHLER_TAGE = 365          # Dividendenzahler: mindestens ein Ex-Tag in so vielen Kalendertagen bis zum Signaltag

NAME = "Dividenden-Monat: Dividendenzahler nur in Monaten kaufen, in denen eine Ausschüttung erwartet wird"
QUELLE = ("Hartzmark & Solomon (2013), „The Dividend Month Premium“, Journal of Financial Economics 109(3), 640–660: "
          "Aktien bringen in Monaten, in denen sie nach ihrem Rhythmus eine Dividende erwarten lassen (Ausschüttung "
          "3, 6, 9 oder 12 Monate vorher), mehr Rendite als andere Aktien und als dieselben Dividendenzahler in den "
          "übrigen Monaten – etwa so viel wie die Value-Prämie, aber ruhiger. Erklärung: Preisdruck durch Anleger, die "
          "Dividenden suchen. Später auch in anderen Ländern gefunden, z. B. in Deutschland (dort vor allem zwischen "
          "Ankündigung und Ex-Tag).")
BESCHREIBUNG = ("Wie der Bot, aber bei Dividendenzahlern fällt ein Kauf-Signal weg, wenn im Signalmonat keine "
                "Ausschüttung erwartet wird – also wenn 3, 6, 9 und 12 Monate vorher kein Ex-Tag lag. Dividendenzahler "
                f"= mindestens ein Ex-Tag in den {ZAHLER_TAGE} Tagen bis zum Signaltag. Die Ex-Tage liest der Prüfstand "
                "aus den Kursen: Am Ex-Tag steigt das Verhältnis von dividendenbereinigtem zu unbereinigtem Schlusskurs "
                "(Spalte „Roh“ im Zwischenspeicher) um mehr als 0,01 % zum Vortag. Kleinere Ausschüttungen zählen nicht "
                "(z. B. 1 Cent je Quartal bei NVIDIA). Aktien ohne Dividende bleiben unverändert. Nur Ex-Tage bis zum "
                "Signaltag – kein Blick in die Zukunft. Stop, Ziel, Größe und alle übrigen Regeln bleiben gleich. "
                "Gegenprobe: je Aktie gleich viele Signale weglassen, aber zufällig.")
VERMUTUNG = ("Kauf-Signale von Dividendenzahlern in Monaten ohne erwartete Ausschüttung laufen schlechter; ohne sie ist "
             "der Bot in allen drei Zeiträumen besser als heute und als zufälliges Weglassen gleich vieler Signale – auf "
             "der Watchlist und auf den fairen Listen aus dem damaligen S&P 500.")
WIDERLEGT_WENN = ("Stufe 1 (Watchlist): in einem Zeitraum weniger Rendite oder mehr als 1 Punkt mehr Rückgang als der "
                  "jetzige Bot, oder nicht besser als die beste von 6 Gegenproben. Stufe 2 (8 faire Listen je Zeitraum): "
                  "in einem Zeitraum im Mittel nicht mehr Rendite, in weniger als 6 von 8 Listen besser, im Mittel mehr "
                  "als 1 Punkt mehr Rückgang oder nicht über jeder Gegenprobe.")
VARIANTEN = ("1, vor dem Rechnen festgelegt: Abstände 3, 6, 9 und 12 Monate wie im Aufsatz, gezählt wird der Monat des "
             f"Ex-Tags, Dividendenzahler = Ex-Tag in den {ZAHLER_TAGE} Tagen davor, Schwelle 0,01 % – keine weiteren "
             "Abstände oder Schwellen.")

_EX = {}  # Ticker -> Ex-Tage aus dem Zwischenspeicher (beim Laden der Kurse gemerkt)


def ex_tage(df):
    """Ex-Dividenden-Tage einer Kursreihe: Tage, an denen das Verhältnis Close (dividendenbereinigt) zu Roh
    (unbereinigt) um mehr als EX_SCHWELLE zum Vortag steigt. Jeder Tag braucht nur seinen und den Vortageskurs.
    None ohne Spalte „Roh“."""
    if df is None or "Roh" not in df or "Close" not in df:
        return None
    with np.errstate(divide="ignore", invalid="ignore"):
        q = (df["Close"].astype(float) / df["Roh"].astype(float)).replace([np.inf, -np.inf], np.nan)
        sprung = q / q.shift(1) - 1
    tage = pd.DatetimeIndex(df.index[(sprung > EX_SCHWELLE).to_numpy()])
    return tage.tz_localize(None) if tage.tz is not None else tage


def _merke_ex_tage():
    """Beim Laden der Kurse (lernen/daten.py) die Ex-Tage je Aktie mitlesen. Die Kurse selbst bleiben unverändert –
    der Rückblick gibt dem Bot nur Open/High/Low/Close/Volume weiter, „Roh“ fehlt dort."""
    if getattr(D.lies_kurse, "_dividenden_monat", False):
        return
    original = D.lies_kurse

    def lies_kurse(cache, t):
        df = original(cache, t)
        if df is not None and t not in _EX:
            _EX[t] = ex_tage(df)
        return df
    lies_kurse._dividenden_monat = True
    D.lies_kurse = lies_kurse


def weg_tage(idx, ex):
    """True an Tagen, an denen die Aktie Dividendenzahler ist (Ex-Tag in den ZAHLER_TAGE bis zum Tag), im Monat aber
    keine Ausschüttung erwartet wird (3, 6, 9 und 12 Monate vorher kein Ex-Tag). Nur Ex-Tage bis zum Tag."""
    idx = pd.DatetimeIndex(idx)
    idx = (idx.tz_localize(None) if idx.tz is not None else idx).normalize()
    if ex is None or len(ex) == 0:
        return np.zeros(len(idx), dtype=bool)
    ex = pd.DatetimeIndex(ex).normalize()
    ex_monate = set((ex.year * 12 + ex.month - 1).tolist())
    monat = idx.year.to_numpy() * 12 + idx.month.to_numpy() - 1
    erwartet = np.array([any(m - k in ex_monate for k in ABSTAENDE) for m in monat.tolist()], dtype=bool)
    ex_ns, tag_ns = np.sort(ex.asi8), idx.asi8
    bis = np.searchsorted(ex_ns, tag_ns, side="right")
    ab = np.searchsorted(ex_ns, tag_ns - ZAHLER_TAGE * 86_400 * 10**9, side="right")
    return ((bis - ab) > 0) & ~erwartet


def _weg(sw):
    def weg(ticker, d, key, feuert, stop, ziel):
        if sw.STRATEGIEN[key]["richtung"] < 0:
            return np.zeros(len(feuert), dtype=bool)  # Shorts (beim Bot aus) bleiben unberührt
        if "_dividenden_weg" not in d:
            d["_dividenden_weg"] = weg_tage(d["idx"], _EX.get(ticker))
        return d["_dividenden_weg"]
    return weg


def anpassen(sw):
    _merke_ex_tage()
    H.filtern(sw, _weg(sw))


def gegenprobe(sw, seed):
    _merke_ex_tage()
    H.filtern(sw, _weg(sw), zufall_seed=seed)
