# 🔬 Saison je Aktie: nicht kaufen in Monaten, in denen die Aktie früher meist schwächer lief

Getestet am 18.12.2026 · Quelle: Heston & Sadka (2008), „Seasonality in the Cross-Section of Stock Returns“, Journal of Financial Economics 87(2), 418–445: Aktien, die in einem Kalendermonat gut liefen, laufen im selben Monat der Folgejahre wieder besser als andere – nachweisbar bis zu 20 Jahre zurück, nicht erklärt durch Quartalszahlen, Dividenden, Größe oder Branche (US-Aktien 1963–2002). Später auch international (Heston & Sadka 2010) und bei vielen Anomalien (Keloharju, Linnainmaa & Nyberg 2016, Journal of Finance), die aber auf saisonale Gegenbewegungen in den übrigen Monaten hinweisen.

Wie der Bot, aber ein Kauf-Signal fällt weg, wenn die Aktie im selben Kalendermonat der Vorjahre (höchstens 10, mindestens 3; nur ganze Monate aus Jahren vor dem Signaljahr, am Abend des Signaltags also bekannt) im Mittel weniger Rendite hatte als in ihren übrigen Monaten derselben Jahre. Mit weniger Vorjahren bleibt das Signal. Stop, Ziel, Größe und alle übrigen Regeln bleiben gleich. Gegenprobe: je Aktie gleich viele Signale weglassen, aber zufällig.

**Ergebnis: nicht überall besser · faire Listen: nicht besser**

**Gesamt: nicht bestanden**

## Stufe 1: heutige Watchlist

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,3 % / −14 % | +13,0 % / −17 % | +7,7 % / −16 % |
| Saison je Aktie: nicht kaufen in Monaten, in denen die Aktie früher meist schwächer lief | +6,8 % / −11 % | +11,9 % / −17 % | +6,2 % / −13 % |
| Gegenprobe Zufall 1 | +11,8 % / −13 % | +12,8 % / −14 % | +3,9 % / −13 % |
| Gegenprobe Zufall 2 | +9,1 % / −17 % | +12,7 % / −19 % | +7,5 % / −13 % |
| Gegenprobe Zufall 3 | +9,8 % / −17 % | +12,5 % / −15 % | +7,5 % / −14 % |
| Gegenprobe Zufall 4 | +12,1 % / −17 % | +12,2 % / −16 % | +9,1 % / −13 % |
| Gegenprobe Zufall 5 | +10,0 % / −17 % | +11,6 % / −16 % | +5,9 % / −15 % |
| Gegenprobe Zufall 6 | +8,7 % / −17 % | +14,5 % / −20 % | +6,0 % / −14 % |

Unterschied in Prozentpunkten: 2010–2014 -4,5, 2015–2021 -1,1, 2022–2026 -1,4

Watchlist, mit Gebühr und Spread, Mittel aus mehreren Läufen. Simulation, keine Anlageberatung.

## Stufe 2: zufällige Aktienlisten aus dem damaligen S&P 500

**Ergebnis: nicht besser**

| Mitte aus 8 Listen: Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +10,1 % / −17 % | +4,8 % / −21 % | +2,0 % / −16 % |
| Saison je Aktie: nicht kaufen in Monaten, in denen die Aktie früher meist schwächer lief | +8,2 % / −16 % | +2,2 % / −23 % | +1,0 % / −15 % |
| Unterschied je Liste (Mitte) | -2,2 Pkt | -1,1 Pkt | -2,2 Pkt |
| Listen mit mehr Rendite | 1 von 8 | 2 von 8 | 3 von 8 |
| Mehr Rückgang (Mitte je Liste) | -0,4 Pkt | +0,9 Pkt | -0,5 Pkt |

Je Zeitraum dieselben 8 Listen mit je 24 Aktien, die am Abend vor dem Start im S&P 500 waren (wie im ehrlichen Bot-Check vom 06.11.2026). Besser nur, wenn in jedem Zeitraum die Idee im Mittel mehr Rendite bringt, in mindestens 6 von 8 Listen mehr Rendite bringt, der größte Rückgang im Mittel höchstens 1 Punkt größer ist und (mit Gegenprobe) die beste Zufalls-Variante geschlagen wird. Aktien, die seitdem aus dem Index geflogen sind, fehlen meist (keine Kurse) – ganz fair ist auch das nicht.
