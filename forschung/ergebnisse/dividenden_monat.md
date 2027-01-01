# 🔬 Dividenden-Monat: Dividendenzahler nur in Monaten kaufen, in denen eine Ausschüttung erwartet wird

Getestet am 01.01.2027 · Quelle: Hartzmark & Solomon (2013), „The Dividend Month Premium“, Journal of Financial Economics 109(3), 640–660: Aktien bringen in Monaten, in denen sie nach ihrem Rhythmus eine Dividende erwarten lassen (Ausschüttung 3, 6, 9 oder 12 Monate vorher), mehr Rendite als andere Aktien und als dieselben Dividendenzahler in den übrigen Monaten – etwa so viel wie die Value-Prämie, aber ruhiger. Erklärung: Preisdruck durch Anleger, die Dividenden suchen. Später auch in anderen Ländern gefunden, z. B. in Deutschland (dort vor allem zwischen Ankündigung und Ex-Tag).

Wie der Bot, aber bei Dividendenzahlern fällt ein Kauf-Signal weg, wenn im Signalmonat keine Ausschüttung erwartet wird – also wenn 3, 6, 9 und 12 Monate vorher kein Ex-Tag lag. Dividendenzahler = mindestens ein Ex-Tag in den 365 Tagen bis zum Signaltag. Die Ex-Tage liest der Prüfstand aus den Kursen: Am Ex-Tag steigt das Verhältnis von dividendenbereinigtem zu unbereinigtem Schlusskurs (Spalte „Roh“ im Zwischenspeicher) um mehr als 0,01 % zum Vortag. Kleinere Ausschüttungen zählen nicht (z. B. 1 Cent je Quartal bei NVIDIA). Aktien ohne Dividende bleiben unverändert. Nur Ex-Tage bis zum Signaltag – kein Blick in die Zukunft. Stop, Ziel, Größe und alle übrigen Regeln bleiben gleich. Gegenprobe: je Aktie gleich viele Signale weglassen, aber zufällig.

**Ergebnis: nicht überall besser · faire Listen: nicht besser**

**Gesamt: nicht bestanden**

## Stufe 1: heutige Watchlist

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,3 % / −14 % | +13,0 % / −17 % | +7,0 % / −16 % |
| Dividenden-Monat: Dividendenzahler nur in Monaten kaufen, in denen eine Ausschüttung erwartet wird | +9,6 % / −17 % | +13,3 % / −17 % | +6,7 % / −14 % |
| Gegenprobe Zufall 1 | +11,1 % / −16 % | +13,9 % / −15 % | +6,1 % / −18 % |
| Gegenprobe Zufall 2 | +12,8 % / −14 % | +11,6 % / −20 % | +6,4 % / −18 % |
| Gegenprobe Zufall 3 | +10,5 % / −18 % | +12,0 % / −17 % | +3,6 % / −17 % |
| Gegenprobe Zufall 4 | +9,9 % / −18 % | +12,8 % / −18 % | +3,6 % / −16 % |
| Gegenprobe Zufall 5 | +10,1 % / −16 % | +12,1 % / −17 % | +4,8 % / −18 % |
| Gegenprobe Zufall 6 | +7,3 % / −18 % | +14,0 % / −16 % | +7,3 % / −15 % |

Unterschied in Prozentpunkten: 2010–2014 -1,7, 2015–2021 +0,3, 2022–2026 -0,3

Watchlist, mit Gebühr und Spread, Mittel aus mehreren Läufen. Simulation, keine Anlageberatung.

## Stufe 2: zufällige Aktienlisten aus dem damaligen S&P 500

**Ergebnis: nicht besser**

| Mitte aus 8 Listen: Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +10,0 % / −16 % | +2,7 % / −21 % | +1,8 % / −15 % |
| Dividenden-Monat: Dividendenzahler nur in Monaten kaufen, in denen eine Ausschüttung erwartet wird | +9,4 % / −16 % | +4,8 % / −19 % | +3,1 % / −12 % |
| Unterschied je Liste (Mitte) | -0,6 Pkt | +0,2 Pkt | -0,2 Pkt |
| Listen mit mehr Rendite | 3 von 8 | 4 von 8 | 3 von 8 |
| Mehr Rückgang (Mitte je Liste) | -0,8 Pkt | -0,2 Pkt | -2,0 Pkt |

Je Zeitraum dieselben 8 Listen mit je 24 Aktien, die am Abend vor dem Start im S&P 500 waren (wie im ehrlichen Bot-Check vom 06.11.2026). Besser nur, wenn in jedem Zeitraum die Idee im Mittel mehr Rendite bringt, in mindestens 6 von 8 Listen mehr Rendite bringt, der größte Rückgang im Mittel höchstens 1 Punkt größer ist und (mit Gegenprobe) die beste Zufalls-Variante geschlagen wird. Aktien, die seitdem aus dem Index geflogen sind, fehlen meist (keine Kurse) – ganz fair ist auch das nicht.
