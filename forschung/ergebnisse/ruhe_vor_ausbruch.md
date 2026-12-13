# 🔬 Ruhe vor dem Ausbruch: nur kaufen, wenn die Tagesspanne zuletzt kleiner war

Getestet am 11.12.2026 · Quelle: Toby Crabel (1990), „Day Trading with Short Term Price Patterns and Opening Range Breakout“: Märkte wechseln zwischen ruhigen Phasen (enge Tagesspannen) und Ausbrüchen (weite Spannen); nach einer ruhigen Phase folgt eher eine große Bewegung. Auch Grundlage von Mustern wie NR7 und der „Volatility Contraction“ (Minervini). Belege für Aktien sind dünn (ein Rückblick auf 1.201 Aktien 1990–2013 fand kaum einen Vorteil).

Wie der Bot, aber ein Kauf-Signal fällt weg, wenn die mittlere Tagesspanne (Hoch minus Tief) der letzten 5 Börsentage nicht kleiner ist als die der letzten 20 Börsentage – jeweils bis einschließlich Signaltag, am Abend bekannt. Stop, Ziel, Größe und alle übrigen Regeln bleiben gleich. Gegenprobe: je Aktie gleich viele Signale weglassen, aber zufällig.

**Ergebnis: nicht überall besser**

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,6 % / −14 % | +12,6 % / −16 % | +8,1 % / −15 % |
| Ruhe vor dem Ausbruch: nur kaufen, wenn die Tagesspanne zuletzt kleiner war | +8,8 % / −16 % | +11,5 % / −22 % | +3,8 % / −12 % |
| Gegenprobe Zufall 1 | +11,7 % / −21 % | +10,2 % / −18 % | +5,4 % / −15 % |
| Gegenprobe Zufall 2 | +9,3 % / −14 % | +11,2 % / −17 % | +6,2 % / −17 % |
| Gegenprobe Zufall 3 | +10,9 % / −20 % | +15,1 % / −12 % | +3,3 % / −15 % |
| Gegenprobe Zufall 4 | +6,8 % / −15 % | +12,4 % / −20 % | +5,4 % / −15 % |
| Gegenprobe Zufall 5 | +5,6 % / −17 % | +7,7 % / −18 % | +7,2 % / −14 % |
| Gegenprobe Zufall 6 | +12,0 % / −15 % | +12,5 % / −14 % | +4,5 % / −18 % |

Unterschied in Prozentpunkten: 2010–2014 -2,8, 2015–2021 -1,1, 2022–2026 -4,3

Watchlist, mit Gebühr und Spread, Mittel aus mehreren Läufen. Simulation, keine Anlageberatung.
