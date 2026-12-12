# 🔮 Kronos-Versuch (nach vorne)

Stand 12.12.2026 · 50 Zukünfte je Signal und Variante, 20 Handelstage. Varianten: small-256 (Kronos-small, Rückblick 256, Temperatur 1,0); small-64 (Kronos-small, Rückblick 64, Temperatur 1,0); small-64-T15 (Kronos-small, Rückblick 64, Temperatur 1,5); base-256 (Kronos-base, Rückblick 256, Temperatur 1,0, nur 3 Signale am Tag). Dazu abgeleitet: Mittel aller Varianten, Mittel ½ + Zufall ½, Mittel geeicht (Schwankung). Nur eine Messung – der Bot kauft nicht danach.

**Fragen:** (1) Sagt Kronos besser voraus, ob zuerst das Ziel oder zuerst der Stop kommt, als ein Zufallsweg ohne Richtung – und als die Ziel-Chance, die der Bot schon anzeigt? (2) Sagt Kronos die Schwankung der nächsten 20 Tage besser voraus, als einfach die letzten 20 Tage fortzuschreiben?

**Vorher festgelegt:** Ab 30 ausgewerteten Signalen je Vorhersage (Watchlist: ab 15 ausgewerteten Tagen) gilt sie als besser, wenn ihr Fehler kleiner ist und das 98-%-Bootstrap-Intervall des Unterschieds ganz unter 0 liegt. Es sind viele Vergleiche – deshalb die strenge Hürde (seit 09.11. abends, vorher 90 %, festgelegt bevor ein Signal ausgewertet war). Die Bot-Formel rechnet ohne Stop und liegt deshalb eher zu hoch.

**Schon in den Probeläufen sichtbar (08./09.11.):** Kronos zieht den Kurs stark zum Durchschnitt des Rückblicks zurück (oft fast alle Zukünfte in dieselbe Richtung), und seine Tageskerzen sind größer als echte. Mehr Zufall (T15) macht die Aussagen vorsichtiger.

## 1. Kauf-Signale des Bots

Noch keine Signale ausgewertet (das geht frühestens 20 Handelstage nach dem Signal).

## 2. Alle Aktien der Watchlist täglich (small-64, small-64-T15, Stop −2 ATR, Ziel +2 ATR)

Gerechnet: 600 an 25 Tagen · ausgewertet: 72 an 3 Tagen · offen: 528. Aktien am selben Tag laufen ähnlich – deshalb zählt die Zahl der Tage, und das Intervall zieht ganze Tage.

**Richtung: Ziel oder Stop zuerst?** (Fehler = Brier-Wert, kleiner ist besser)

| Vorhersage | Anzahl | Brier Kronos | Brier Zufallsweg | Unterschied (98-%-Intervall) | Ø Chance Kronos | wirklich Ziel zuerst | Urteil gegen Zufallsweg |
|---|---:|---:|---:|---|---:|---:|---|
| small-64 | 72 | 0,516 | 0,218 | +0,298 (+0,289 bis +0,314) | 57% | 22% | noch zu wenig Tage (3 von 15) |
| small-64-T15 | 72 | 0,477 | 0,218 | +0,259 (+0,234 bis +0,271) | 57% | 22% | noch zu wenig Tage (3 von 15) |
| Mittel aller Varianten | 72 | 0,490 | 0,218 | +0,272 (+0,255 bis +0,288) | 57% | 22% | noch zu wenig Tage (3 von 15) |
| Mittel ½ + Zufall ½ | 72 | 0,314 | 0,218 | +0,096 (+0,090 bis +0,101) | 50% | 22% | noch zu wenig Tage (3 von 15) |

**Schwankung: mittlere Tagesspanne der nächsten 20 Tage** (Fehler = mittlere Abweichung; „Rangfolge“ = Spearman-Korrelation mit der echten Spanne, ohne Urteil)

| Vorhersage | Anzahl | Fehler Kronos | Fehler „letzte 20 Tage“ | Unterschied (98-%-Intervall) | Ø Kronos | Ø echt | Rangfolge Kronos / letzte 20 T. | Urteil |
|---|---:|---:|---:|---|---:|---:|---:|---|
| small-64 | 72 | 0,77 % | 0,68 % | +0,09 (-0,05 bis +0,25) | 4,80 % | 4,85 % | +0,90 / +0,92 | noch zu wenig Tage (3 von 15) |
| small-64-T15 | 72 | 3,02 % | 0,68 % | +2,34 (+2,15 bis +2,53) | 7,80 % | 4,85 % | +0,87 / +0,92 | noch zu wenig Tage (3 von 15) |
| Mittel aller Varianten | 72 | 1,64 % | 0,68 % | +0,97 (+0,81 bis +1,15) | 6,30 % | 4,85 % | +0,89 / +0,92 | noch zu wenig Tage (3 von 15) |

## Alle Kauf-Signale

| Signaltag | Aktie | Stop / Ziel | small-256: Ziel / Stop · Mitte 20 T. | small-64: Ziel / Stop · Mitte 20 T. | small-64-T15: Ziel / Stop · Mitte 20 T. | base-256: Ziel / Stop · Mitte 20 T. | Zufallsweg Ziel | Bot-Formel | Ergebnis |
|---|---|---|---|---|---|---|---:|---:|---|
| 2026-11-13 | INTU | -11,0 / +11,0 % | 22% / 64% · -7,3 % | 40% / 26% · -3,0 % | 30% / 66% · -4,9 % | 26% / 72% · -9,2 % | 43% | 33 % | offen |
| 2026-11-12 | INTU | -11,5 / +11,5 % | 12% / 72% · -11,7 % | 34% / 22% · -1,8 % | 30% / 62% · -4,6 % | 16% / 84% · -3,7 % | 43% | 31 % | offen |

Offen: 2 Signale warten auf ihre 20 Handelstage. Watchlist-Einzelwerte: `forschung/kronos_liste_log.json`. Kronos-Code: `forschung/kronos_modell/` (MIT-Lizenz). Hintergrund: `gehirn/Notizen/Wissen – Kronos (KI-Zukunftsfächer).md`. Simulation, keine Anlageberatung.
