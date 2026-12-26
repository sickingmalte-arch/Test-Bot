# 🔮 Kronos-Versuch (nach vorne)

Stand 26.12.2026 · 50 Zukünfte je Signal und Variante, 20 Handelstage. Varianten: small-256 (Kronos-small, Rückblick 256, Temperatur 1,0); small-64 (Kronos-small, Rückblick 64, Temperatur 1,0); small-64-T15 (Kronos-small, Rückblick 64, Temperatur 1,5); base-256 (Kronos-base, Rückblick 256, Temperatur 1,0, nur 3 Signale am Tag). Dazu abgeleitet: Mittel aller Varianten, Mittel ½ + Zufall ½, Mittel geeicht (Schwankung). Nur eine Messung – der Bot kauft nicht danach.

**Fragen:** (1) Sagt Kronos besser voraus, ob zuerst das Ziel oder zuerst der Stop kommt, als ein Zufallsweg ohne Richtung – und als die Ziel-Chance, die der Bot schon anzeigt? (2) Sagt Kronos die Schwankung der nächsten 20 Tage besser voraus, als einfach die letzten 20 Tage fortzuschreiben?

**Vorher festgelegt:** Ab 30 ausgewerteten Signalen je Vorhersage (Watchlist: ab 15 ausgewerteten Tagen) gilt sie als besser, wenn ihr Fehler kleiner ist und das 98-%-Bootstrap-Intervall des Unterschieds ganz unter 0 liegt. Es sind viele Vergleiche – deshalb die strenge Hürde (seit 09.11. abends, vorher 90 %, festgelegt bevor ein Signal ausgewertet war). Die Bot-Formel rechnet ohne Stop und liegt deshalb eher zu hoch.

**Schon in den Probeläufen sichtbar (08./09.11.):** Kronos zieht den Kurs stark zum Durchschnitt des Rückblicks zurück (oft fast alle Zukünfte in dieselbe Richtung), und seine Tageskerzen sind größer als echte. Mehr Zufall (T15) macht die Aussagen vorsichtiger.

## 1. Kauf-Signale des Bots

**Richtung: Ziel oder Stop zuerst?** (Fehler = Brier-Wert, kleiner ist besser)

| Vorhersage | Anzahl | Brier Kronos | Brier Zufallsweg | Unterschied (98-%-Intervall) | Ø Chance Kronos | wirklich Ziel zuerst | Urteil gegen Zufallsweg | Brier Bot-Formel | Urteil gegen Bot-Formel |
|---|---:|---:|---:|---|---:|---:|---|---:|---|
| small-256 | 2 | 0,031 | 0,185 | -0,154 (-0,167 bis -0,140) | 17% | 0% | noch zu wenig Signale (2 von 30) | 0,102 (Kronos 0,031, 2) | noch zu wenig Signale (2 von 30) |
| small-64 | 2 | 0,138 | 0,185 | -0,047 (-0,066 bis -0,028) | 37% | 0% | noch zu wenig Signale (2 von 30) | 0,102 (Kronos 0,138, 2) | noch zu wenig Signale (2 von 30) |
| small-64-T15 | 2 | 0,090 | 0,185 | -0,095 (-0,098 bis -0,091) | 30% | 0% | noch zu wenig Signale (2 von 30) | 0,102 (Kronos 0,090, 2) | noch zu wenig Signale (2 von 30) |
| base-256 | 2 | 0,047 | 0,185 | -0,138 (-0,156 bis -0,121) | 21% | 0% | noch zu wenig Signale (2 von 30) | 0,102 (Kronos 0,047, 2) | noch zu wenig Signale (2 von 30) |
| Mittel aller Varianten | 2 | 0,070 | 0,185 | -0,115 (-0,129 bis -0,101) | 26% | 0% | noch zu wenig Signale (2 von 30) | 0,102 (Kronos 0,070, 2) | noch zu wenig Signale (2 von 30) |
| Mittel ½ + Zufall ½ | 2 | 0,120 | 0,185 | -0,065 (-0,074 bis -0,056) | 35% | 0% | noch zu wenig Signale (2 von 30) | 0,102 (Kronos 0,120, 2) | noch zu wenig Signale (2 von 30) |

**Schwankung: mittlere Tagesspanne der nächsten 20 Tage** (Fehler = mittlere Abweichung; „Rangfolge“ = Spearman-Korrelation mit der echten Spanne, ohne Urteil)

| Vorhersage | Anzahl | Fehler Kronos | Fehler „letzte 20 Tage“ | Unterschied (98-%-Intervall) | Ø Kronos | Ø echt | Rangfolge Kronos / letzte 20 T. | Urteil |
|---|---:|---:|---:|---|---:|---:|---:|---|
| small-256 | 2 | 0,71 % | 0,82 % | -0,11 (-0,16 bis -0,06) | 5,07 % | 4,36 % | – / – | noch zu wenig Signale (2 von 30) |
| small-64 | 2 | 0,38 % | 0,82 % | -0,44 (-0,53 bis -0,35) | 3,99 % | 4,36 % | – / – | noch zu wenig Signale (2 von 30) |
| small-64-T15 | 2 | 2,37 % | 0,82 % | +1,55 (+1,49 bis +1,62) | 6,73 % | 4,36 % | – / – | noch zu wenig Signale (2 von 30) |
| base-256 | 2 | 4,42 % | 0,82 % | +3,61 (+3,21 bis +4,01) | 8,79 % | 4,36 % | – / – | noch zu wenig Signale (2 von 30) |
| Mittel aller Varianten | 2 | 1,78 % | 0,82 % | +0,96 (+0,80 bis +1,12) | 6,14 % | 4,36 % | – / – | noch zu wenig Signale (2 von 30) |

## 2. Alle Aktien der Watchlist täglich (small-64, small-64-T15, Stop −2 ATR, Ziel +2 ATR)

Gerechnet: 768 an 32 Tagen · ausgewertet: 312 an 13 Tagen · offen: 456. Aktien am selben Tag laufen ähnlich – deshalb zählt die Zahl der Tage, und das Intervall zieht ganze Tage.

**Richtung: Ziel oder Stop zuerst?** (Fehler = Brier-Wert, kleiner ist besser)

| Vorhersage | Anzahl | Brier Kronos | Brier Zufallsweg | Unterschied (98-%-Intervall) | Ø Chance Kronos | wirklich Ziel zuerst | Urteil gegen Zufallsweg |
|---|---:|---:|---:|---|---:|---:|---|
| small-64 | 312 | 0,453 | 0,211 | +0,242 (+0,154 bis +0,297) | 61% | 20% | noch zu wenig Tage (13 von 15) |
| small-64-T15 | 312 | 0,413 | 0,211 | +0,202 (+0,139 bis +0,246) | 60% | 20% | noch zu wenig Tage (13 von 15) |
| Mittel aller Varianten | 312 | 0,426 | 0,211 | +0,215 (+0,139 bis +0,265) | 60% | 20% | noch zu wenig Tage (13 von 15) |
| Mittel ½ + Zufall ½ | 312 | 0,273 | 0,211 | +0,062 (+0,019 bis +0,087) | 51% | 20% | noch zu wenig Tage (13 von 15) |

**Schwankung: mittlere Tagesspanne der nächsten 20 Tage** (Fehler = mittlere Abweichung; „Rangfolge“ = Spearman-Korrelation mit der echten Spanne, ohne Urteil)

| Vorhersage | Anzahl | Fehler Kronos | Fehler „letzte 20 Tage“ | Unterschied (98-%-Intervall) | Ø Kronos | Ø echt | Rangfolge Kronos / letzte 20 T. | Urteil |
|---|---:|---:|---:|---|---:|---:|---:|---|
| small-64 | 312 | 1,10 % | 0,68 % | +0,43 (+0,23 bis +0,64) | 5,32 % | 4,71 % | +0,91 / +0,92 | noch zu wenig Tage (13 von 15) |
| small-64-T15 | 312 | 4,00 % | 0,68 % | +3,32 (+2,77 bis +3,88) | 8,69 % | 4,71 % | +0,88 / +0,92 | noch zu wenig Tage (13 von 15) |
| Mittel aller Varianten | 312 | 2,37 % | 0,68 % | +1,69 (+1,27 bis +2,13) | 7,00 % | 4,71 % | +0,89 / +0,92 | noch zu wenig Tage (13 von 15) |

## Alle Kauf-Signale

| Signaltag | Aktie | Stop / Ziel | small-256: Ziel / Stop · Mitte 20 T. | small-64: Ziel / Stop · Mitte 20 T. | small-64-T15: Ziel / Stop · Mitte 20 T. | base-256: Ziel / Stop · Mitte 20 T. | Zufallsweg Ziel | Bot-Formel | Ergebnis |
|---|---|---|---|---|---|---|---:|---:|---|
| 2026-12-24 | NFLX | -8,5 / +8,5 % | 30% / 16% · +2,5 % | 22% / 40% · +1,6 % | 24% / 76% · -5,9 % | 66% / 34% · +15,0 % | 38% | 33 % | offen |
| 2026-12-24 | GOOGL | -9,2 / +9,2 % | 56% / 6% · +6,4 % | 12% / 64% · -3,2 % | 30% / 70% · -0,6 % | 96% / 4% · +13,1 % | 36% | 42 % | offen |
| 2026-12-21 | NFLX | -9,5 / +9,5 % | 76% / 24% · +10,4 % | 26% / 50% · -2,2 % | 24% / 74% · -0,8 % | 72% / 28% · +24,5 % | 35% | 28 % | offen |
| 2026-12-21 | CRWV | -28,4 / +28,4 % | 72% / 24% · +27,0 % | 20% / 58% · -12,2 % | 22% / 76% · +4,5 % | 88% / 12% · +64,2 % | 36% | 44 % | offen |
| 2026-12-18 | PLTR | -13,3 / +13,3 % | 0% / 100% · -25,5 % | 0% / 52% · -9,1 % | 0% / 94% · -12,4 % | – | 43% | 47 % | offen |
| 2026-12-18 | META | -10,8 / +10,8 % | 0% / 90% · -9,7 % | 6% / 28% · -3,8 % | 16% / 78% · -8,3 % | 0% / 100% · -11,1 % | 38% | 45 % | offen |
| 2026-12-18 | AMZN | -9,5 / +9,5 % | 4% / 12% · -2,2 % | 0% / 24% · -3,7 % | 0% / 50% · -3,8 % | 0% / 10% · -2,7 % | 33% | 35 % | offen |
| 2026-12-18 | AMD | -21,4 / +21,4 % | 0% / 58% · -9,4 % | 16% / 50% · -7,0 % | 16% / 84% · +0,1 % | 0% / 90% · -18,9 % | 35% | 47 % | offen |
| 2026-11-13 | INTU | -11,0 / +11,0 % | 22% / 64% · -7,3 % | 40% / 26% · -3,0 % | 30% / 66% · -4,9 % | 26% / 72% · -9,2 % | 43% | 33 % | stop |
| 2026-11-12 | INTU | -11,5 / +11,5 % | 12% / 72% · -11,7 % | 34% / 22% · -1,8 % | 30% / 62% · -4,6 % | 16% / 84% · -3,7 % | 43% | 31 % | stop |

Offen: 8 Signale warten auf ihre 20 Handelstage. Watchlist-Einzelwerte: `forschung/kronos_liste_log.json`. Kronos-Code: `forschung/kronos_modell/` (MIT-Lizenz). Hintergrund: `gehirn/Notizen/Wissen – Kronos (KI-Zukunftsfächer).md`. Simulation, keine Anlageberatung.
