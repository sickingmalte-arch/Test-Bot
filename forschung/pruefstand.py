"""Prüfstand des Forschungs-Bots: testet eine Idee aus forschung/ideen/<name>.py ehrlich gegen den jetzigen Bot.

Gleicher Test wie bei allen früheren Ideen (gehirn/Notizen/Was der Bot schon weiß.md): echter Bot auf der Watchlist,
2010–2014, 2015–2021 und 2022–2026, mit Gebühr und Spread, mehrere Läufe mit gemischter Reihenfolge der Aktien.

Eine Idee ist eine kleine Python-Datei mit
  NAME = "kurzer Name", QUELLE = "Link", BESCHREIBUNG = "in einfachen Worten"
  def anpassen(sw): ...            # verändert den Bot (Modul swing_scanner) nur für den Test
  def gegenprobe(sw, seed): ...    # optional: dieselbe Art Änderung, aber zufällig (z. B. zufällige Aktien zuerst)
Statt anpassen kann eine Idee auch ein EIGENES DEPOT sein (andere Art Strategie, z. B. einmal im Monat umschichten):
  def depot(cache, von, bis): ...          # Wertverlauf in Euro (siehe forschung/rotation.py)
  def zufall(cache, von, bis, seed): ...   # optional: dieselbe Regel mit zufällig gewählten Aktien
  KOMBI_BOT = 0.5                          # optional: halb Swing-Bot, halb eigenes Depot
  VERMUTUNG, WIDERLEGT_WENN, VARIANTEN     # vor dem Rechnen festgelegt (siehe CLAUDE.md)
Oder ein eigener Prüfablauf: def pruefen(P, a, watch, sektor_von) -> (urteil, plus, mehr, markdown), P = dieses Modul.
Ein eigenes Depot besteht nur, wenn es in allen drei Zeiträumen mehr Rendite pro Rückgang bringt als der Swing-Bot,
nicht tiefer fällt als der Nasdaq-100 beim Halten und (mit Gegenprobe) besser ist als 19 von 20 Zufallsdepots.
Ergebnis: forschung/ergebnisse/<name>.json und .md, Zeile in forschung/ergebnisse/uebersicht.json.

Zwei Stufen für Ideen mit anpassen (seit 14.12.2026, Wunsch des Besitzers – vor dem Rechnen festgelegt):
  Stufe 1 – heutige Watchlist: wie bisher (urteil): in allen drei Zeiträumen mindestens so viel Rendite, höchstens
    1 Punkt mehr Rückgang und (mit gegenprobe) mehr Rendite als die beste von 6 Zufalls-Varianten.
  Stufe 2 – faire Listen: Die Watchlist ist mit dem Wissen von heute gewählt und sieht im Rückblick zu gut aus. Deshalb
    rechnet der Prüfstand den Bot ohne und mit der Idee zusätzlich auf je 8 Zufallslisten aus dem damaligen S&P 500
    (dieselben Listen wie im ehrlichen Bot-Check vom 06.11.2026: am Abend vor dem Start gezogen, so viele Aktien wie die
    Watchlist). Besser nur, wenn in jedem Zeitraum (urteil_fair)
      - die Idee im Mittel (Median der Unterschiede je Liste) mehr Rendite bringt,
      - in mindestens 6 von 8 Listen mehr Rendite bringt,
      - der größte Rückgang im Mittel höchstens 1 Punkt größer ist und
      - (mit gegenprobe) ihr Mittel über dem Mittel jeder von 6 Zufalls-Varianten liegt. Die Gegenproben laufen auf den
        fairen Listen nur, wenn die ersten drei Punkte erfüllt sind.
  Bestanden hat eine Idee nur, wenn sie beide Stufen schafft (gesamt). Fehlt Stufe 2 (Fehler oder --ohne-fair), gilt
  sie als nicht bestanden. Eigene Depots und eigene Prüfabläufe rechnen Stufe 2 nicht von selbst; ein eigener
  Prüfablauf kann pruefe_fair aufrufen."""
import argparse
import datetime as dt
import importlib
import importlib.util
import json
import math
import os
import sys
import time
import traceback

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
sys.path.insert(0, os.path.join(WURZEL, "lernen"))
sys.path.insert(0, WURZEL)
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import daten as D  # noqa: E402
import rueckblick as R  # noqa: E402

sys.path.insert(0, HIER)
import rotation as ROT  # noqa: E402

ENDE = pd.Timestamp.today().normalize() - pd.Timedelta(days=2)
ZUFALL_LAEUFE = 6
DEPOT_ZUFALL = 20  # Gegenprobe für eigene Depots: 20 Zufallsdepots, die Idee muss mindestens 19 schlagen
FAIR_ANTEIL = 0.75  # Stufe 2: in mindestens 3/4 der fairen Listen (6 von 8) mehr Rendite
FAIR_TIEFER = 1.0   # Stufe 2: größter Rückgang im Mittel höchstens 1 Punkt größer


def lade_idee(pfad):
    spec = importlib.util.spec_from_file_location("idee", pfad)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def lauf_listen(cache, listen, sektor_von, laeufe, aendern=None):
    """Der Bot (mit der Änderung aendern) auf jeder Aktienliste je Zeitraum: listen = {von: [Liste, …]} ->
    {von: [Kennzahlen je Liste]}. Immer vom unveränderten Bot ausgehend, mit Gebühr wie im echten Depot."""
    importlib.reload(R.sw)  # immer vom unveränderten Bot ausgehen
    R.sw.GEBUEHR = float(os.environ.get("GEBUEHR", "0"))  # wie im echten Depot (Variable GEBUEHR)
    if aendern:
        aendern(R.sw)
    try:
        return {von: [R.jetziger_bot(cache, liste, sektor_von, von, min(pd.Timestamp(bis), ENDE), laeufe)
                      for liste in listen[von]] for von, bis in R.ZEITRAEUME.values()}
    finally:
        importlib.reload(R.sw)


def lauf(cache, watch, sektor_von, laeufe, aendern=None):
    """Der Bot (mit der Änderung aendern) auf der Watchlist: {von: Kennzahlen}."""
    erg = lauf_listen(cache, {von: [watch] for von, _ in R.ZEITRAEUME.values()}, sektor_von, laeufe, aendern)
    return {von: werte[0] for von, werte in erg.items()}


def faire_listen(cache, n):
    """Stufe 2: je Zeitraum die 8 Zufallslisten aus dem damaligen S&P 500 – genau wie im ehrlichen Bot-Check vom
    06.11.2026 (am Abend vor dem Start gezogen, n Aktien je Liste, fester Zufall: jedes Mal dieselben Listen)."""
    ideen = os.path.join(HIER, "ideen")
    if ideen not in sys.path:
        sys.path.insert(0, ideen)
    import bot_ehrliche_aktienliste as EHRLICH  # dieselbe Auswahl wie im Check vom 06.11.
    T = ROT.tabellen(cache)
    if T["wechsel"] is None:
        T["wechsel"] = ROT.index_wechsel(cache)
    aus = {}
    for von, _ in R.ZEITRAEUME.values():
        i = int(T["tage"].searchsorted(pd.Timestamp(von))) - 1  # Abend vor dem Start
        kand = EHRLICH._kandidaten(ROT, T, i)
        aus[von] = [sorted(str(t) for t in np.random.default_rng([z, T["tage"][i].year]).choice(kand, n, replace=False))
                    for z in range(EHRLICH.ZIEHUNGEN)]
    return aus


def lauf_mit_verlauf(cache, watch, sektor_von, laeufe):
    """Wie lauf() für den jetzigen Bot, merkt sich dazu den Wertverlauf des ersten Laufs je Zeitraum (für KOMBI_BOT)."""
    kurven = []

    def merken(sw):
        original = sw.simuliere_depot

        def neu(*a, **k):
            dep = original(*a, **k)
            kurven.append(dep["verlauf"])
            return dep
        sw.simuliere_depot = neu
    basis = lauf(cache, watch, sektor_von, laeufe, merken)
    return basis, {von: kurven[i * laeufe] for i, von in enumerate(basis)}


def _q(e):
    return e["rendite"] / max(e["rueckgang"], 0.1)


def urteil_depot(basis, erg, zufall, qqq):
    """Drei Prüfungen je Zeitraum: Rendite pro Rückgang besser als der Swing-Bot, Rückgang nicht größer als beim
    Nasdaq-100 halten, und (mit Gegenprobe) höchstens 1 von 20 Zufallsdepots so gut oder besser."""
    pruef = {v: {"bot": _q(erg[v]) > _q(basis[v]), "nasdaq": erg[v]["rueckgang"] <= qqq[v]["rueckgang"]} for v in basis}
    if zufall:
        for v in basis:
            pruef[v]["zufall"] = sum(z[v]["rendite"] >= erg[v]["rendite"] for z in zufall) <= len(zufall) // 20
    fehlt = []
    if not all(p["bot"] for p in pruef.values()):
        fehlt.append("nicht überall mehr Rendite pro Rückgang als der Swing-Bot")
    if not all(p["nasdaq"] for p in pruef.values()):
        fehlt.append("fällt tiefer als der Nasdaq-100 beim Halten")
    if zufall and not all(p["zufall"] for p in pruef.values()):
        fehlt.append("nicht besser als Zufall")
    text = "besteht alle Prüfungen" if not fehlt else "; ".join(fehlt)
    return text, {v: erg[v]["rendite"] - basis[v]["rendite"] for v in basis}, pruef


def markdown_depot(idee, basis, erg, zufall, qqq, spy, text, pruef):
    namen = dict(zip((v for v, _ in R.ZEITRAEUME.values()), R.ZEITRAEUME))
    z = [f"# 🔬 {idee.NAME}", "", f"Getestet am {dt.date.today():%d.%m.%Y} · Quelle: {getattr(idee, 'QUELLE', '–')}", "",
         getattr(idee, "BESCHREIBUNG", ""), ""]
    for titel, feld in (("Vermutung", "VERMUTUNG"), ("Widerlegt, wenn", "WIDERLEGT_WENN"), ("Varianten", "VARIANTEN")):
        if hasattr(idee, feld):
            z.append(f"- **{titel}:** {getattr(idee, feld)}")
    z += ["", f"**Ergebnis: {text}**", "",
          "| Rendite pro Jahr / größter Rückgang (Rendite pro Rückgang) | " + " | ".join(R.ZEITRAEUME) + " |",
          "|---|" + "---:|" * len(R.ZEITRAEUME)]
    f = lambda e: f"{e['rendite']:+.1f} % / −{e['rueckgang']:.0f} % ({_q(e):.2f})".replace(".", ",")  # noqa: E731
    zeile = lambda titel, d: "| " + titel + " | " + " | ".join(f(d[v]) for v in basis) + " |"  # noqa: E731
    z += [zeile("Swing-Bot (jetzt)", basis), zeile("**" + idee.NAME + "**", erg)]
    if zufall:
        z.append("| Zufallsdepots (20×): Spanne der Rendite | " + " | ".join(
            f"{min(x[v]['rendite'] for x in zufall):+.1f} bis {max(x[v]['rendite'] for x in zufall):+.1f} % "
            f"(Mitte {np.median([x[v]['rendite'] for x in zufall]):+.1f} %)".replace(".", ",") for v in basis) + " |")
    z += [zeile("Nasdaq-100 halten", qqq), zeile("S&P 500 halten", spy), "",
          "| Prüfung | " + " | ".join(R.ZEITRAEUME) + " |", "|---|" + "---:|" * len(R.ZEITRAEUME)]
    for k, titel in (("bot", "mehr Rendite pro Rückgang als der Swing-Bot"), ("nasdaq", "nicht tiefer als Nasdaq halten"),
                     ("zufall", "besser als 19 von 20 Zufallsdepots")):
        if all(k in pruef[v] for v in basis):
            z.append(f"| {titel} | " + " | ".join("✅" if pruef[v][k] else "❌" for v in basis) + " |")
    if all("orders_jahr" in erg[v] for v in basis):
        z += ["", "Orders pro Jahr: " + ", ".join(f"{namen[v]} {erg[v]['orders_jahr']:.0f}" for v in basis)]
    z += ["", "In Euro, mit Spread (0,1 % je Order) und Gebühr, Entscheidung zum Monatsende, Handel am nächsten Tag zur "
          "Eröffnung. Aktienliste von heute (S&P 500 und Nasdaq-100): rückblickend zu gut, deshalb zählt der Vergleich "
          "mit Zufall aus derselben Liste. Simulation, keine Anlageberatung."]
    return "\n".join(z) + "\n"


def pruefe_depot(a, idee, watch, sektor_von):
    basis, kurven = lauf_mit_verlauf(a.cache, watch, sektor_von, a.laeufe)
    perioden = {von: min(pd.Timestamp(bis), ENDE) for von, bis in R.ZEITRAEUME.values()}
    anteil = float(getattr(idee, "KOMBI_BOT", 0) or 0)

    def mess(kurve, v):
        return ROT.kennzahlen(ROT.kombi(kurven[v], kurve, anteil) if anteil else kurve)
    erg = {v: mess(idee.depot(a.cache, v, b), v) for v, b in perioden.items()}
    qqq = {v: ROT.kennzahlen(ROT.halten(a.cache, "QQQ", v, b)) for v, b in perioden.items()}
    spy = {v: ROT.kennzahlen(ROT.halten(a.cache, "SPY", v, b)) for v, b in perioden.items()}
    zufall = []
    if hasattr(idee, "zufall"):
        zufall = [{v: mess(idee.zufall(a.cache, v, b, seed), v) for v, b in perioden.items()}
                  for seed in range(DEPOT_ZUFALL)]
    text, plus, pruef = urteil_depot(basis, erg, zufall, qqq)
    md = markdown_depot(idee, basis, erg, zufall, qqq, spy, text, pruef)
    return {"basis": basis, "idee": erg, "zufall": zufall, "nasdaq_halten": qqq, "sp500_halten": spy,
            "pruefungen": pruef, "kombi_bot": anteil}, text, plus, md


def urteil(basis, idee, zufall):
    plus = {v: idee[v]["rendite"] - basis[v]["rendite"] for v in basis}
    tiefer = {v: idee[v]["rueckgang"] - basis[v]["rueckgang"] for v in basis}
    ueberall = all(x >= 0 for x in plus.values()) and all(x <= 1 for x in tiefer.values())
    if not ueberall:
        return "nicht überall besser", plus
    if zufall:
        # schlägt die Idee auch die beste Zufalls-Variante in jedem Zeitraum?
        if all(idee[v]["rendite"] > max(z[v]["rendite"] for z in zufall) for v in basis):
            return "überall besser, auch besser als Zufall", plus
        return "überall besser, aber nicht besser als Zufall", plus
    if min(plus.values()) < 2:
        return "überall besser, aber weniger als 2 Punkte (kann Zufall sein, Gegenprobe nötig)", plus
    return "überall besser", plus


def urteil_fair(basis, idee, zufall=()):
    """Urteil der Stufe 2 (siehe oben). basis, idee: {von: [Kennzahlen je faire Liste]} mit denselben Listen in
    derselben Reihenfolge; zufall: Liste solcher Ergebnisse der Gegenprobe. -> (Text, Zahlen je Zeitraum)."""
    je = {}
    for v in basis:
        dr = [i["rendite"] - b["rendite"] for b, i in zip(basis[v], idee[v], strict=True)]
        dd = [i["rueckgang"] - b["rueckgang"] for b, i in zip(basis[v], idee[v], strict=True)]
        je[v] = {"plus": float(np.median(dr)), "besser": int(sum(x > 0 for x in dr)), "listen": len(dr),
                 "tiefer": float(np.median(dd))}
    if not all(j["plus"] > 0 and j["besser"] >= math.ceil(FAIR_ANTEIL * j["listen"]) and j["tiefer"] <= FAIR_TIEFER
               for j in je.values()):
        return "nicht besser", je
    if not zufall:
        return "besser", je
    for v in basis:
        je[v]["zufall_beste"] = max(float(np.median([x["rendite"] for x in z[v]])) for z in zufall)
        je[v]["zufall"] = bool(np.median([i["rendite"] for i in idee[v]]) > je[v]["zufall_beste"])
    if all(j["zufall"] for j in je.values()):
        return "besser, auch besser als Zufall", je
    return "besser, aber nicht besser als Zufall", je


def pruefe_fair(a, n, sektor_von, anpassen, gegenprobe=None):
    """Stufe 2: den Bot ohne und mit der Änderung auf den fairen Listen rechnen. Ein Fehler bricht den Prüfstand nicht
    ab (Stufe 1 bleibt gespeichert), die Idee gilt dann aber als nicht bestanden."""
    t0 = time.time()
    try:
        listen = faire_listen(a.cache, n)
        basis = lauf_listen(a.cache, listen, sektor_von, a.laeufe)
        erg = lauf_listen(a.cache, listen, sektor_von, a.laeufe, anpassen)
        text, je = urteil_fair(basis, erg)
        zufall = []
        if text != "nicht besser" and gegenprobe is not None:
            zufall = [lauf_listen(a.cache, listen, sektor_von, a.laeufe, lambda sw, s=seed: gegenprobe(sw, s))
                      for seed in range(ZUFALL_LAEUFE)]
            text, je = urteil_fair(basis, erg, zufall)
    except Exception as e:  # noqa: BLE001 – Stufe 1 bleibt gültig, ohne Stufe 2 besteht die Idee nicht
        traceback.print_exc()
        return {"urteil": f"nicht gerechnet ({type(e).__name__}: {e})"[:200]}
    print(f"Faire Listen: {text} ({time.time() - t0:.0f} s)")
    return {"urteil": text, "je": je, "aktien_je_liste": n, "listen": listen, "basis": basis, "idee": erg,
            "zufall": zufall}


def gesamt(text, fair):
    """Gesamturteil aus Stufe 1 (text) und Stufe 2 (fair): bestanden nur, wenn beide Stufen bestehen."""
    besteht = (text in ("überall besser, auch besser als Zufall", "überall besser")
               and fair["urteil"] in ("besser, auch besser als Zufall", "besser"))
    return f"{text} · faire Listen: {fair['urteil']}", besteht


def markdown_fair(fair, name):
    """Abschnitt „Stufe 2“ für die Ergebnis-Datei."""
    z = ["", "## Stufe 2: zufällige Aktienlisten aus dem damaligen S&P 500", "", f"**Ergebnis: {fair['urteil']}**"]
    if "je" not in fair:
        return "\n".join(z + [""])
    vs, je = list(fair["basis"]), fair["je"]
    pkt = lambda x: f"{x:+.1f} Pkt".replace(".", ",")  # noqa: E731

    def mitte(liste):
        return (f"{np.median([x['rendite'] for x in liste]):+.1f} % / "
                f"−{np.median([x['rueckgang'] for x in liste]):.0f} %").replace(".", ",")
    z += ["", f"| Mitte aus {je[vs[0]]['listen']} Listen: Rendite pro Jahr / größter Rückgang | "
          + " | ".join(R.ZEITRAEUME) + " |", "|---|" + "---:|" * len(vs),
          "| Jetziger Bot | " + " | ".join(mitte(fair["basis"][v]) for v in vs) + " |",
          f"| {name} | " + " | ".join(mitte(fair["idee"][v]) for v in vs) + " |",
          "| Unterschied je Liste (Mitte) | " + " | ".join(pkt(je[v]["plus"]) for v in vs) + " |",
          "| Listen mit mehr Rendite | " + " | ".join(f"{je[v]['besser']} von {je[v]['listen']}" for v in vs) + " |",
          "| Mehr Rückgang (Mitte je Liste) | " + " | ".join(pkt(je[v]["tiefer"]) for v in vs) + " |"]
    if fair.get("zufall"):
        z.append(f"| Beste von {len(fair['zufall'])} Gegenproben (Mitte der Rendite) | " + " | ".join(
            f"{je[v]['zufall_beste']:+.1f} %".replace(".", ",") for v in vs) + " |")
    z += ["", f"Je Zeitraum dieselben {je[vs[0]]['listen']} Listen mit je {fair['aktien_je_liste']} Aktien, die am Abend "
          "vor dem Start im S&P 500 waren (wie im ehrlichen Bot-Check vom 06.11.2026). Besser nur, wenn in jedem Zeitraum "
          "die Idee im Mittel mehr Rendite bringt, in mindestens 6 von 8 Listen mehr Rendite bringt, der größte Rückgang "
          "im Mittel höchstens 1 Punkt größer ist und (mit Gegenprobe) die beste Zufalls-Variante geschlagen wird. "
          "Aktien, die seitdem aus dem Index geflogen sind, fehlen meist (keine Kurse) – ganz fair ist auch das nicht."]
    return "\n".join(z) + "\n"


def markdown(name, idee, basis, erg, zufall, text, plus, fair=None, besteht=None):
    """Ergebnis-Datei. Mit fair (Stufe 2) und besteht (Gesamturteil aus gesamt) kommen beide Stufen hinein."""
    z = [f"# 🔬 {idee.NAME}", "", f"Getestet am {dt.date.today():%d.%m.%Y} · Quelle: {getattr(idee, 'QUELLE', '–')}", "",
         getattr(idee, "BESCHREIBUNG", ""), "", f"**Ergebnis: {text}**", ""]
    if fair is not None:
        z += ["**Gesamt: " + ("beide Stufen bestanden – übernehmen erst nach deinem „Ja“" if besteht else
                              "nicht bestanden") + "**", "", "## Stufe 1: heutige Watchlist", ""]
    z += ["| Rendite pro Jahr / größter Rückgang | " + " | ".join(R.ZEITRAEUME) + " |",
          "|---|" + "---:|" * len(R.ZEITRAEUME)]
    zeile = lambda titel, e: "| " + titel + " | " + " | ".join(  # noqa: E731
        f"{e[v]['rendite']:+.1f} % / −{e[v]['rueckgang']:.0f} %".replace(".", ",") for v in basis) + " |"
    z += [zeile("Jetziger Bot", basis), zeile(idee.NAME, erg)]
    for i, e in enumerate(zufall):
        z.append(zeile(f"Gegenprobe Zufall {i + 1}", e))
    z += ["", "Unterschied in Prozentpunkten: " + ", ".join(f"{k} {plus[v]:+.1f}".replace(".", ",")
                                                         for k, v in zip(R.ZEITRAEUME, basis)), "",
          "Watchlist, mit Gebühr und Spread, Mittel aus mehreren Läufen. Simulation, keine Anlageberatung."]
    return "\n".join(z) + "\n" + (markdown_fair(fair, idee.NAME) if fair is not None else "")


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("idee", help="Pfad zu forschung/ideen/<name>.py")
    p.add_argument("--cache", default="lern_cache")
    p.add_argument("--laeufe", type=int, default=8)
    p.add_argument("--ohne-fair", action="store_true",
                   help="nur Stufe 1 rechnen (schneller zum Ausprobieren – die Idee gilt dann als nicht bestanden)")
    a = p.parse_args(argv)
    t0 = time.time()
    name = os.path.splitext(os.path.basename(a.idee))[0]
    idee = lade_idee(a.idee)
    uni = pd.read_csv(os.path.join(a.cache, "universum.csv"))
    sektor_von = dict(zip(uni["ticker"], uni["sektor"]))
    watch = [t for t in D.watchlist() if D.lies_kurse(a.cache, t) is not None]
    if hasattr(idee, "pruefen"):  # eigener Prüfablauf (z. B. Bot-Check), bekommt den Prüfstand mit allen Werkzeugen
        text, plus, mehr, md = idee.pruefen(sys.modules[__name__], a, watch, sektor_von)
        speichern(name, idee, text, plus, mehr, md, t0)
        return
    if hasattr(idee, "depot"):
        mehr, text, plus, md = pruefe_depot(a, idee, watch, sektor_von)
        speichern(name, idee, text, plus, mehr, md, t0)
        return
    basis = lauf(a.cache, watch, sektor_von, a.laeufe)
    erg = lauf(a.cache, watch, sektor_von, a.laeufe, idee.anpassen)
    zufall = []
    if hasattr(idee, "gegenprobe"):
        for seed in range(ZUFALL_LAEUFE):
            zufall.append(lauf(a.cache, watch, sektor_von, a.laeufe, lambda sw, s=seed: idee.gegenprobe(sw, s)))
    text_watch, plus = urteil(basis, erg, zufall)
    print(f"Heutige Watchlist: {text_watch} ({time.time() - t0:.0f} s)")
    fair = ({"urteil": "nicht gerechnet (--ohne-fair)"} if a.ohne_fair else
            pruefe_fair(a, len(watch), sektor_von, idee.anpassen, getattr(idee, "gegenprobe", None)))
    text, besteht = gesamt(text_watch, fair)
    speichern(name, idee, text, plus, {"urteil_watchlist": text_watch, "besteht": besteht, "basis": basis, "idee": erg,
                                       "zufall": zufall, "fair": fair},
              markdown(name, idee, basis, erg, zufall, text, plus, fair, besteht), t0)


def speichern(name, idee, text, plus, mehr, md, t0):
    aus = os.path.join(HIER, "ergebnisse")
    os.makedirs(aus, exist_ok=True)
    with open(os.path.join(aus, name + ".json"), "w", encoding="utf-8") as f:
        json.dump({"name": idee.NAME, "datei": name, "datum": f"{dt.date.today()}", "quelle": getattr(idee, "QUELLE", None),
                   "urteil": text, "plus": plus, **mehr, "sekunden": round(time.time() - t0)}, f, ensure_ascii=False,
                  indent=1)
    with open(os.path.join(aus, name + ".md"), "w", encoding="utf-8") as f:
        f.write(md)
    basis = mehr["basis"]
    pfad = os.path.join(aus, "uebersicht.json")
    try:
        with open(pfad, encoding="utf-8") as f:
            liste = json.load(f)
    except (OSError, ValueError):
        liste = []
    liste = [x for x in liste if x.get("datei") != name] + [
        {"datum": f"{dt.date.today()}", "datei": name, "name": idee.NAME, "urteil": text,
         "plus": [round(plus[v], 1) for v in basis], **({"besteht": mehr["besteht"]} if "besteht" in mehr else {})}]
    with open(pfad, "w", encoding="utf-8") as f:
        json.dump(liste, f, ensure_ascii=False, indent=1)
    print(f"{idee.NAME}: {text} ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
