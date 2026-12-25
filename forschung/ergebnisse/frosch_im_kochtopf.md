# 🔬 Frosch im Kochtopf: nur kaufen, wenn die Aktie im letzten Jahr an mehr Tagen stieg als fiel

Getestet am 25.12.2026 · Quelle: Da, Gurun & Warachka (2014), „Frog in the Pan: Continuous Information and Momentum“, Review of Financial Studies 27(7), 2171–2218: Anleger reagieren zu schwach auf Nachrichten, die in vielen kleinen Schritten kommen, und stark auf wenige große Sprünge. Momentum hält deshalb bei stetigen Kursverläufen länger an (US-Aktien, 6 Monate danach: +5,94 % bei stetigen, −2,07 % bei sprunghaften Verläufen). Maß: Informations-Diskretheit ID = Vorzeichen der Rendite × (Anteil Minus-Tage − Anteil Plus-Tage) über 12 Monate ohne den letzten. Später auch außerhalb der USA bestätigt.

Wie der Bot, aber ein Kauf-Signal fällt weg, wenn die Aktie in den Handelstagen t−252 bis t−21 (12 Monate ohne den letzten, wie im Aufsatz) an mehr Tagen gefallen als gestiegen ist (Schlusskurs gegen Vortag). Für Kauf-Signale ist das genau die Regel aus dem Aufsatz: Bei Gewinnern fallen die sprunghaften weg (Anstieg in wenigen großen Sprüngen, hohe ID), bei Verlierern die stetig fallenden (niedrige ID – der Rückgang läuft laut Aufsatz weiter). Mit weniger als 200 Tagesrenditen im Fenster bleibt das Signal. Stop, Ziel, Größe und alle übrigen Regeln bleiben gleich. Gegenprobe: je Aktie gleich viele Signale weglassen, aber zufällig.

**Ergebnis: nicht überall besser · faire Listen: nicht gerechnet (HTTPError: HTTP Error 404: Not Found)**

**Gesamt: nicht bestanden**

## Stufe 1: heutige Watchlist

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,3 % / −14 % | +13,0 % / −17 % | +6,9 % / −16 % |
| Frosch im Kochtopf: nur kaufen, wenn die Aktie im letzten Jahr an mehr Tagen stieg als fiel | +7,5 % / −14 % | +12,9 % / −17 % | +7,4 % / −16 % |
| Gegenprobe Zufall 1 | +10,4 % / −18 % | +12,2 % / −17 % | +6,5 % / −16 % |
| Gegenprobe Zufall 2 | +14,4 % / −15 % | +13,5 % / −16 % | +8,1 % / −15 % |
| Gegenprobe Zufall 3 | +12,2 % / −13 % | +14,4 % / −15 % | +6,8 % / −19 % |
| Gegenprobe Zufall 4 | +9,6 % / −16 % | +11,3 % / −16 % | +7,8 % / −17 % |
| Gegenprobe Zufall 5 | +11,0 % / −13 % | +10,7 % / −19 % | +8,2 % / −15 % |
| Gegenprobe Zufall 6 | +9,6 % / −16 % | +15,1 % / −16 % | +6,0 % / −17 % |

Unterschied in Prozentpunkten: 2010–2014 -3,8, 2015–2021 -0,1, 2022–2026 +0,6

Watchlist, mit Gebühr und Spread, Mittel aus mehreren Läufen. Simulation, keine Anlageberatung.

## Stufe 2: zufällige Aktienlisten aus dem damaligen S&P 500

**Ergebnis: nicht gerechnet (HTTPError: HTTP Error 404: Not Found)**
