# 🔬 Ruhe vor dem Ausbruch: nur kaufen, wenn die Tagesspanne zuletzt kleiner war

Getestet am 14.12.2026 · Quelle: Toby Crabel (1990), „Day Trading with Short Term Price Patterns and Opening Range Breakout“: Märkte wechseln zwischen ruhigen Phasen (enge Tagesspannen) und Ausbrüchen (weite Spannen); nach einer ruhigen Phase folgt eher eine große Bewegung. Auch Grundlage von Mustern wie NR7 und der „Volatility Contraction“ (Minervini). Belege für Aktien sind dünn (ein Rückblick auf 1.201 Aktien 1990–2013 fand kaum einen Vorteil).

Wie der Bot, aber ein Kauf-Signal fällt weg, wenn die mittlere Tagesspanne (Hoch minus Tief) der letzten 5 Börsentage nicht kleiner ist als die der letzten 20 Börsentage – jeweils bis einschließlich Signaltag, am Abend bekannt. Stop, Ziel, Größe und alle übrigen Regeln bleiben gleich. Gegenprobe: je Aktie gleich viele Signale weglassen, aber zufällig.

**Ergebnis: nicht überall besser · faire Listen: nicht besser**

**Gesamt: nicht bestanden**

## Stufe 1: heutige Watchlist

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,6 % / −14 % | +12,6 % / −16 % | +8,4 % / −16 % |
| Ruhe vor dem Ausbruch: nur kaufen, wenn die Tagesspanne zuletzt kleiner war | +8,8 % / −16 % | +11,5 % / −22 % | +4,2 % / −12 % |
| Gegenprobe Zufall 1 | +11,7 % / −21 % | +10,2 % / −18 % | +5,8 % / −16 % |
| Gegenprobe Zufall 2 | +9,3 % / −14 % | +11,2 % / −17 % | +6,2 % / −17 % |
| Gegenprobe Zufall 3 | +10,9 % / −20 % | +15,1 % / −12 % | +3,5 % / −15 % |
| Gegenprobe Zufall 4 | +6,8 % / −15 % | +12,4 % / −20 % | +5,2 % / −13 % |
| Gegenprobe Zufall 5 | +5,6 % / −17 % | +7,7 % / −18 % | +7,0 % / −13 % |
| Gegenprobe Zufall 6 | +12,0 % / −15 % | +12,5 % / −14 % | +4,5 % / −18 % |

Unterschied in Prozentpunkten: 2010–2014 -2,8, 2015–2021 -1,1, 2022–2026 -4,1

Watchlist, mit Gebühr und Spread, Mittel aus mehreren Läufen. Simulation, keine Anlageberatung.

## Stufe 2: zufällige Aktienlisten aus dem damaligen S&P 500

**Ergebnis: nicht besser**

| Mitte aus 8 Listen: Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +10,3 % / −17 % | +5,2 % / −21 % | +2,6 % / −15 % |
| Ruhe vor dem Ausbruch: nur kaufen, wenn die Tagesspanne zuletzt kleiner war | +11,5 % / −12 % | +1,9 % / −21 % | +2,9 % / −15 % |
| Unterschied je Liste (Mitte) | +0,5 Pkt | -0,9 Pkt | +1,2 Pkt |
| Listen mit mehr Rendite | 5 von 8 | 2 von 8 | 5 von 8 |
| Mehr Rückgang (Mitte je Liste) | -4,5 Pkt | +1,0 Pkt | -1,1 Pkt |

Je Zeitraum dieselben 8 Listen mit je 24 Aktien, die am Abend vor dem Start im S&P 500 waren (wie im ehrlichen Bot-Check vom 06.11.2026). Besser nur, wenn in jedem Zeitraum die Idee im Mittel mehr Rendite bringt, in mindestens 6 von 8 Listen mehr Rendite bringt, der größte Rückgang im Mittel höchstens 1 Punkt größer ist und (mit Gegenprobe) die beste Zufalls-Variante geschlagen wird. Aktien, die seitdem aus dem Index geflogen sind, fehlen meist (keine Kurse) – ganz fair ist auch das nicht.
