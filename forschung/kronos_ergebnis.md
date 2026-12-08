# 🔮 Kronos-Versuch (nach vorne)

Stand 08.12.2026 · 50 Zukünfte je Signal und Variante, 20 Handelstage. Varianten: small-256 (Kronos-small, Rückblick 256, Temperatur 1,0); small-64 (Kronos-small, Rückblick 64, Temperatur 1,0); small-64-T15 (Kronos-small, Rückblick 64, Temperatur 1,5); base-256 (Kronos-base, Rückblick 256, Temperatur 1,0, nur 3 Signale am Tag). Dazu abgeleitet: Mittel aller Varianten, Mittel ½ + Zufall ½, Mittel geeicht (Schwankung). Nur eine Messung – der Bot kauft nicht danach.

**Fragen:** (1) Sagt Kronos besser voraus, ob zuerst das Ziel oder zuerst der Stop kommt, als ein Zufallsweg ohne Richtung – und als die Ziel-Chance, die der Bot schon anzeigt? (2) Sagt Kronos die Schwankung der nächsten 20 Tage besser voraus, als einfach die letzten 20 Tage fortzuschreiben?

**Vorher festgelegt:** Ab 30 ausgewerteten Signalen je Vorhersage (Watchlist: ab 15 ausgewerteten Tagen) gilt sie als besser, wenn ihr Fehler kleiner ist und das 98-%-Bootstrap-Intervall des Unterschieds ganz unter 0 liegt. Es sind viele Vergleiche – deshalb die strenge Hürde (seit 09.11. abends, vorher 90 %, festgelegt bevor ein Signal ausgewertet war). Die Bot-Formel rechnet ohne Stop und liegt deshalb eher zu hoch.

**Schon in den Probeläufen sichtbar (08./09.11.):** Kronos zieht den Kurs stark zum Durchschnitt des Rückblicks zurück (oft fast alle Zukünfte in dieselbe Richtung), und seine Tageskerzen sind größer als echte. Mehr Zufall (T15) macht die Aussagen vorsichtiger.

## 1. Kauf-Signale des Bots

Noch keine Signale ausgewertet (das geht frühestens 20 Handelstage nach dem Signal).

## 2. Alle Aktien der Watchlist täglich (small-64, small-64-T15, Stop −2 ATR, Ziel +2 ATR)

Gerechnet: 504 an 21 Tagen · ausgewertet: 24 an 1 Tagen · offen: 480. Aktien am selben Tag laufen ähnlich – deshalb zählt die Zahl der Tage, und das Intervall zieht ganze Tage.

**Richtung: Ziel oder Stop zuerst?** (Fehler = Brier-Wert, kleiner ist besser)

| Vorhersage | Anzahl | Brier Kronos | Brier Zufallsweg | Unterschied (98-%-Intervall) | Ø Chance Kronos | wirklich Ziel zuerst | Urteil gegen Zufallsweg |
|---|---:|---:|---:|---|---:|---:|---|
| small-64 | 24 | 0,531 | 0,239 | +0,291 (+0,291 bis +0,291) | 61% | 33% | noch zu wenig Tage (1 von 15) |
| small-64-T15 | 24 | 0,509 | 0,239 | +0,270 (+0,270 bis +0,270) | 62% | 33% | noch zu wenig Tage (1 von 15) |
| Mittel aller Varianten | 24 | 0,512 | 0,239 | +0,272 (+0,273 bis +0,273) | 61% | 33% | noch zu wenig Tage (1 von 15) |
| Mittel ½ + Zufall ½ | 24 | 0,335 | 0,239 | +0,096 (+0,096 bis +0,096) | 52% | 33% | noch zu wenig Tage (1 von 15) |

**Schwankung: mittlere Tagesspanne der nächsten 20 Tage** (Fehler = mittlere Abweichung; „Rangfolge“ = Spearman-Korrelation mit der echten Spanne, ohne Urteil)

| Vorhersage | Anzahl | Fehler Kronos | Fehler „letzte 20 Tage“ | Unterschied (98-%-Intervall) | Ø Kronos | Ø echt | Rangfolge Kronos / letzte 20 T. | Urteil |
|---|---:|---:|---:|---|---:|---:|---:|---|
| small-64 | 24 | 0,69 % | 0,74 % | -0,05 (-0,05 bis -0,05) | 4,78 % | 4,93 % | +0,91 / +0,92 | noch zu wenig Tage (1 von 15) |
| small-64-T15 | 24 | 2,89 % | 0,74 % | +2,15 (+2,15 bis +2,15) | 7,73 % | 4,93 % | +0,87 / +0,92 | noch zu wenig Tage (1 von 15) |
| Mittel aller Varianten | 24 | 1,54 % | 0,74 % | +0,80 (+0,81 bis +0,81) | 6,25 % | 4,93 % | +0,88 / +0,92 | noch zu wenig Tage (1 von 15) |

## Alle Kauf-Signale

| Signaltag | Aktie | Stop / Ziel | small-256: Ziel / Stop · Mitte 20 T. | small-64: Ziel / Stop · Mitte 20 T. | small-64-T15: Ziel / Stop · Mitte 20 T. | base-256: Ziel / Stop · Mitte 20 T. | Zufallsweg Ziel | Bot-Formel | Ergebnis |
|---|---|---|---|---|---|---|---:|---:|---|
| 2026-11-13 | INTU | -11,0 / +11,0 % | 22% / 64% · -7,3 % | 40% / 26% · -3,0 % | 30% / 66% · -4,9 % | 26% / 72% · -9,2 % | 43% | 33 % | offen |
| 2026-11-12 | INTU | -11,5 / +11,5 % | 12% / 72% · -11,7 % | 34% / 22% · -1,8 % | 30% / 62% · -4,6 % | 16% / 84% · -3,7 % | 43% | 31 % | offen |

Offen: 2 Signale warten auf ihre 20 Handelstage. Watchlist-Einzelwerte: `forschung/kronos_liste_log.json`. Kronos-Code: `forschung/kronos_modell/` (MIT-Lizenz). Hintergrund: `gehirn/Notizen/Wissen – Kronos (KI-Zukunftsfächer).md`. Simulation, keine Anlageberatung.
