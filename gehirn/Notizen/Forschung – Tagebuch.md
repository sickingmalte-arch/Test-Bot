---
tags: [forschung, tagebuch]
---
# 🔬 Forschung – Tagebuch

Hier schreibt der Forschungs-Bot jede geprüfte Idee auf, auch die, die durchfallen. Neueste oben. Zurück zur [[Start|Startseite]] · alle Tests auf einen Blick: [[Notizen/Was der Bot schon weiß]] · wie der Forschungs-Bot arbeitet: `forschung/README.md`.

> [!info] So wird geprüft
> - Echter Bot auf der Watchlist, 2010–2014, 2015–2021, 2022–2026, mit Gebühr und Spread.
> - Seit 14.12.2026 zweite Stufe: dieselbe Idee auf 8 Zufallslisten je Zeitraum aus dem damaligen S&P 500. Bestanden nur mit beiden Stufen.
> - Übernommen wird nur, was überall hilft. Ideen, die nur sortieren oder auswählen, müssen zusätzlich den Zufall schlagen (Gegenprobe), weil schon die Reihenfolge die Rendite um bis zu ±2 Punkte im Jahr verschiebt.
> - Eingebaut wird nur per Pull Request nach deinem „Ja“.

## 01.01.2027 (Freitag) · Dividenden-Monat: Dividendenzahler nur in Monaten kaufen, in denen eine Ausschüttung erwartet wird

**Idee** (Freitags-Idee aus der Forschung): Hartzmark & Solomon (2013, *Journal of Financial Economics*), „The Dividend Month Premium“ – Aktien bringen in Monaten, in denen nach ihrem Rhythmus eine Dividende zu erwarten ist (Ausschüttung 3, 6, 9 oder 12 Monate vorher), mehr Rendite als andere Aktien und als dieselben Aktien in den übrigen Monaten; Erklärung: Preisdruck durch Anleger, die Dividenden suchen. Für den Bot: Bei Dividendenzahlern (Ex-Tag in den 365 Tagen davor) fällt ein Kauf-Signal weg, wenn im Signalmonat keine Ausschüttung erwartet wird. Die Ex-Tage liest der Prüfstand aus den Kursen: Am Ex-Tag springt das Verhältnis von dividendenbereinigtem zu unbereinigtem Schlusskurs (mehr als 0,01 %). Vor dem Rechnen festgelegt: 1 Variante, keine weiteren Abstände oder Schwellen; Gegenprobe: je Aktie gleich viele Signale zufällig weglassen.

**Stufe 1 – Watchlist:**

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,3 % / −14 % | +13,0 % / −17 % | +7,0 % / −16 % |
| Dividenden-Monat | +9,6 % / −17 % | +13,3 % / −17 % | +6,7 % / −14 % |
| Zufällig gleich viele Signale weg (6 Läufe, nur Rendite) | +7,3 bis +12,8 % | +11,6 bis +14,0 % | +3,6 bis +7,3 % |

**Stufe 2 – je Zeitraum 8 faire Listen aus dem damaligen S&P 500:** Unterschied je Liste im Mittel −0,6 / +0,2 / −0,2 Punkte, mehr Rendite nur in 3 / 4 / 3 von 8 Listen (Mitte: Bot +10,0 / +2,7 / +1,8 %, mit der Idee +9,4 / +4,8 / +3,1 % im Jahr; Rückgang −0,8 / −0,2 / −2,0 Punkte). Wie beim Frosch liegt die Mitte der Renditen mit der Idee in zwei Zeiträumen höher, Liste für Liste verglichen ist sie aber meist schlechter – der Unterschied kommt von den Listen, nicht von der Idee.

**Ergebnis:** nicht übernommen, beide Stufen nicht bestanden. Auf der Watchlist 2010–2014 weniger Rendite (−1,7 Punkte) und 3 Punkte mehr Rückgang, 2015–2021 kaum besser (+0,3), 2022–2026 etwas schlechter (−0,3) – in allen drei Zeiträumen mitten im Zufall. Der Filter trifft genug Signale für eine klare Aussage: Auf der Watchlist fallen 7–14 % der Trades weg (100–113 statt 107–128 im Jahr), auf den fairen Listen 14–18 %, weil dort mehr Dividendenzahler sind. Die Trefferquote bleibt fast gleich (55–58 statt 57–59 %). Vermutlich ist die Prämie aus dem Aufsatz für den Bot zu klein: Sie gilt für einen ganzen Monat im Schnitt, die Trades des Bots laufen nur wenige Tage bis Stop oder Ziel.

**Daten geprüft:** Die Ex-Tage werden in allen drei Zeiträumen gefunden (die Zahl der Trades sinkt auch 2010–2014), die unbereinigten Kurse im Zwischenspeicher reichen also weit genug zurück.

## 25.12.2026 (Freitag) · Frosch im Kochtopf: nur kaufen, wenn die Aktie im letzten Jahr an mehr Tagen stieg als fiel

**Idee** (Freitags-Idee aus der Forschung): Da, Gurun & Warachka (2014, *Review of Financial Studies*), „Frog in the Pan“ – wie der Frosch im langsam erhitzten Wasser bemerken Anleger Nachrichten kaum, die in vielen kleinen Schritten kommen. Ein Anstieg aus vielen kleinen Plus-Tagen läuft deshalb länger weiter als einer aus wenigen großen Sprüngen (US-Aktien, 6 Monate danach: +5,94 % bei stetigen, −2,07 % bei sprunghaften Verläufen). Für den Bot: Ein Kauf-Signal fällt weg, wenn die Aktie in den 12 Monaten davor (ohne den letzten Monat, Handelstage t−252 bis t−21) an mehr Tagen gefallen als gestiegen ist. Vor dem Rechnen festgelegt: 1 Variante, keine weiteren Fenster oder Schwellen; Gegenprobe: je Aktie gleich viele Signale zufällig weglassen.

**Stufe 1 – Watchlist:**

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,3 % / −14 % | +13,0 % / −17 % | +6,9 % / −16 % |
| Frosch im Kochtopf | +7,5 % / −14 % | +12,9 % / −17 % | +7,4 % / −16 % |
| Zufällig gleich viele Signale weg (6 Läufe, nur Rendite) | +9,6 bis +14,4 % | +10,7 bis +15,1 % | +6,0 bis +8,2 % |

**Stufe 2 – je Zeitraum 8 faire Listen aus dem damaligen S&P 500:** Unterschied je Liste im Mittel +0,2 / −0,3 / −0,2 Punkte, mehr Rendite nur in 5 / 3 / 3 von 8 Listen (Mitte: Bot +9,9 / +2,7 / +2,3 %, mit der Idee +10,5 / +3,9 / +2,9 % im Jahr; Rückgang −2,0 / +0,1 / −0,3 Punkte). Die Mitte der Renditen liegt mit der Idee zwar höher, aber Liste für Liste verglichen ist sie in zwei Zeiträumen meist schlechter.

**Ergebnis:** nicht übernommen, beide Stufen nicht bestanden. 2010–2014 deutlich weniger Rendite (−3,8 Punkte, schlechter als jede der 6 zufälligen Gegenproben), danach fast gleich (−0,1 / +0,6 Punkte) und mitten im Zufall. Der Filter trifft nur wenige Signale: Es fallen 4–9 % der Trades weg (97–123 statt 107–128 im Jahr), denn der Bot kauft meist Aktien, die ohnehin an mehr Tagen stiegen. Die Trefferquote bleibt fast gleich (56–59 %), der Gewinn je Trade ist nur 2022–2026 höher (0,16 statt 0,14 R).

**Nebenbei repariert:** Stufe 2 lief zuerst nicht (Fehler 404). Die Liste der früheren S&P-500-Mitglieder (github.com/fja05680/sp500) wurde ab dem 20.12.2026 neu aufgebaut (vor 2019 jetzt mit den damaligen Kürzeln) und am 21.12. umbenannt. Der Prüfstand holt sie jetzt fest im Stand vom 07.09.2026 – mit dem liefen alle Tests seit dem 06.11. Die fairen Listen 2010–2014 sind deshalb genau dieselben wie am 18.12. Die für 2015–2021 und 2022–2026 weichen leicht ab: Zur Wahl stehen nur Aktien, die heute im S&P 500 oder Nasdaq-100 sind, und am 21.12. fielen MOS und ARE aus dem Index. Bot und Idee laufen auf denselben Listen, der Vergleich bleibt also fair.

## 18.12.2026 (Freitag) · Saison je Aktie: nicht kaufen in Monaten, in denen die Aktie früher meist schwächer lief

**Idee** (Freitags-Idee aus der Forschung): Heston & Sadka (2008, *Journal of Financial Economics*) – Aktien, die in einem Kalendermonat gut liefen, laufen im selben Monat der Folgejahre wieder besser als andere, nachweisbar bis zu 20 Jahre zurück (US-Aktien 1963–2002). Für den Bot: Ein Kauf-Signal fällt weg, wenn die Aktie im selben Kalendermonat der Vorjahre (höchstens 10, mindestens 3, nur Jahre vor dem Signaljahr) im Mittel schwächer lief als in ihren übrigen Monaten. Vor dem Rechnen festgelegt: eine Variante; widerlegt, wenn sie in einem Zeitraum weniger bringt oder den Zufall nicht schlägt – auf der Watchlist oder auf den fairen Listen.

**Stufe 1 – Watchlist:**

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,3 % / −14 % | +13,0 % / −17 % | +7,7 % / −16 % |
| Saison je Aktie | +6,8 % / −11 % | +11,9 % / −17 % | +6,2 % / −13 % |
| Zufällig gleich viele Signale weg (6 Läufe, nur Rendite) | +8,7 bis +12,1 % | +11,6 bis +14,5 % | +3,9 bis +9,1 % |

**Stufe 2 – je Zeitraum 8 faire Listen aus dem damaligen S&P 500:** Unterschied je Liste im Mittel −2,2 / −1,1 / −2,2 Punkte, mehr Rendite nur in 1 / 2 / 3 von 8 Listen (Mitte: Bot +10,1 / +4,8 / +2,0 %, mit der Idee +8,2 / +2,2 / +1,0 % im Jahr; Rückgang −0,4 / +0,9 / −0,5 Punkte).

**Ergebnis:** nicht übernommen, beide Stufen nicht bestanden. In allen drei Zeiträumen weniger Rendite (−4,5 / −1,1 / −1,4 Punkte), 2010–2014 sogar weniger als jede zufällige Auswahl. Es fällt rund ein Fünftel bis ein Viertel der Trades weg (87–103 statt 106–128 im Jahr). Die Trefferquote bleibt gleich (57–59 %), aber der Gewinn je Trade sinkt (0,09–0,13 statt 0,13–0,14 R). Der größte Rückgang ist 2010–2014 und 2022–2026 kleiner (−11 / −13 statt −14 / −16 %), 2015–2021 etwas größer; Rendite pro Rückgang ist zweimal schlechter und einmal gleich. Die Saison einer Aktie aus bis zu 10 Vorjahren hilft den kurzen Swing-Trades des Bots nicht. Rechenzeit für beide Stufen rund 6 Minuten bei GitHub.

## 14.12.2026 · Prüfstand jetzt mit zwei Stufen: auch auf fairen Aktienlisten

**Wunsch des Besitzers.** Bisher rechnete der Prüfstand jede Idee nur mit der heutigen Watchlist. Die ist mit dem Wissen von heute gewählt (oft, weil die Aktien stark gestiegen sind) und sieht im Rückblick zu gut aus – mit zufälligen Aktien aus dem damaligen S&P 500 brachte der Bot am 06.11. nur +11,6 / +3,2 / +3,3 % im Jahr statt +13,3 / +11,9 / +8,1 %. Neu rechnet der Prüfstand jede Idee zusätzlich auf je 8 Zufallslisten pro Zeitraum mit 24 Aktien, die am Abend vor dem Start im S&P 500 waren (dieselben Listen wie am 06.11.). Vor dem Rechnen festgelegt: Stufe 2 besteht nur, wenn die Idee in jedem Zeitraum im Mittel mehr Rendite bringt, in mindestens 6 von 8 Listen besser ist, der größte Rückgang im Mittel höchstens 1 Punkt größer wird und sie (mit Gegenprobe) die beste von 6 Zufalls-Varianten schlägt. Übernommen werden kann nur, was beide Stufen besteht. An den Kaufregeln ändert sich nichts.

**Probe mit „Ruhe vor dem Ausbruch“** (neu gerechnet, Kurse bis 11.12.; Stufe 1 deshalb im letzten Zeitraum leicht anders: −2,8 / −1,1 / −4,1 Punkte statt −4,3):

| Mitte aus 8 fairen Listen: Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +10,3 % / −17 % | +5,2 % / −21 % | +2,6 % / −15 % |
| Ruhe vor dem Ausbruch | +11,5 % / −12 % | +1,9 % / −21 % | +2,9 % / −15 % |
| Unterschied je Liste (Mitte) | +0,5 Pkt | −0,9 Pkt | +1,2 Pkt |
| Listen mit mehr Rendite | 5 von 8 | 2 von 8 | 5 von 8 |

**Ergebnis:** Auch auf den fairen Listen nicht besser – 2015–2021 klar schlechter, in den anderen Zeiträumen nur knapp und nicht in genug Listen. Nebenbei sichtbar: Auf fairen Listen bringt der jetzige Bot deutlich weniger als auf der Watchlist (+10,3 / +5,2 / +2,6 statt +11,6 / +12,6 / +8,4 % im Jahr). Rechenzeit für beide Stufen rund 5 Minuten bei GitHub.

## 11.12.2026 (Freitag) · Ruhe vor dem Ausbruch: nur kaufen, wenn die Tagesspanne zuletzt kleiner war

**Idee** (Freitags-Idee aus der Forschung): Toby Crabel (1990, „Day Trading with Short Term Price Patterns and Opening Range Breakout“) – nach ruhigen Tagen mit kleiner Spanne (z. B. „NR7“) folgen oft größere Bewegungen. Belege dafür gibt es vor allem bei Terminkontrakten, für Aktien sind sie dünn. Für den Bot: Ein Kauf-Signal zählt nur, wenn die mittlere Tagesspanne (Hoch minus Tief) der letzten 5 Tage kleiner war als die der letzten 20 Tage. Vorab festgelegt: 1 Variante (5 gegen 20 Tage, keine anderen Fenster); widerlegt, wenn ein Zeitraum weniger Rendite oder mehr als 1 Punkt mehr Rückgang bringt oder die Idee nicht die beste von 6 Gegenproben schlägt. Gegenprobe: gleich viele Signale zufällig auslassen.

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,6 % / −14 % | +12,6 % / −16 % | +8,1 % / −15 % |
| Nur nach ruhigen Tagen kaufen | +8,8 % / −16 % | +11,5 % / −22 % | +3,8 % / −12 % |
| Zufällig gleich viele Signale weg (6 Läufe, nur Rendite) | +5,6 bis +12,0 % | +7,7 bis +15,1 % | +3,3 bis +7,2 % |

**Ergebnis:** nicht übernommen. In allen drei Zeiträumen weniger Rendite (−2,8 / −1,1 / −4,3 Punkte), 2015–2021 dazu 6 Punkte mehr Rückgang. Es fallen rund ein Fünftel bis ein Viertel der Trades weg (86–99 statt 106–128 im Jahr), die Trefferquote bleibt gleich oder sinkt (2022–2026: 54,6 statt 58,1 %). Die Idee liegt mitten im Bereich der zufälligen Auswahl: Ob es vor dem Signal ruhig war, sagt bei den Signalen des Bots nichts über den Erfolg.

## 09.12.2026 · Experimentier-Depot jetzt ohne Marktfilter

**Wunsch des Besitzers** („Der Bot darf wieder handeln“, gewählt: Versuchs-Depot ohne Filter, ab heute): Das Übungsdepot kauft seit Mitte November nicht, weil der Nasdaq-100 unter seiner 200-Tage-Linie liegt. Ob der Filter hilft, ist offen – im Rückblick lag der Unterschied im Zufallsbereich. Das Übungsdepot behält den Filter (Kaufregeln eingefroren bis Ende Januar 2027), das Experimentier-Depot kauft ab dem 09.12. ohne ihn. Der Vergleich beider Depots zeigt live, was der Filter kostet oder bringt. Unter 30 Trades ist das nur eine Vermutung.

Das bisherige Experiment „Lernmodell: beste Punktzahl zuerst“ (02.11.–08.12., 9 abgeschlossene Trades, Depotwert 9.864,82 € = −1,4 %, noch 1 offene Position TSLA) ist damit beendet und liegt in `forschung/experiment_archiv/`. Mit 9 Trades gibt es dazu keine Aussage.

## 04.12.2026 (Freitag) · Sommerpause: keine neuen Käufe von Mai bis Oktober („Sell in May“)

**Idee** (Freitags-Idee aus der Forschung): Bouman & Jacobsen (2002, *American Economic Review*) – Aktien bringen von November bis April deutlich mehr als von Mai bis Oktober („Sell in May and go away“, Halloween-Effekt), in 36 von 37 Ländern. Mit neueren Daten bestätigt (Andrade, Chhaochharia & Fuerst 2013), für die USA aber bezweifelt (Maberly & Pierce 2004). Für den Bot: Kauf-Signale auslassen, wenn der Kauf in die Monate Mai bis Oktober fiele. Offene Positionen laufen normal weiter, der Marktfilter bleibt. Vorab festgelegt: 1 Variante (Mai–Oktober wie in der Studie); widerlegt, wenn ein Zeitraum weniger Rendite oder mehr als 1 Punkt mehr Rückgang bringt oder die Idee nicht die beste von 6 Gegenproben schlägt. Gegenprobe: gleich viele zusätzliche Pausentage in gleich langen Blöcken an zufälligen Stellen.

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,5 % / −15 % | +12,5 % / −17 % | +7,7 % / −15 % |
| Sommerpause (Mai–Oktober) | +9,2 % / −12 % | +5,3 % / −16 % | +2,7 % / −18 % |
| Zufällige Pausen gleicher Länge (6 Läufe, nur Rendite) | +0,8 bis +12,2 % | +1,2 bis +7,9 % | −0,5 bis +6,3 % |

**Ergebnis:** nicht übernommen. In allen drei Zeiträumen weniger Rendite (−2,4 / −7,3 / −5,1 Punkte), 2022–2026 sogar 2 Punkte mehr Rückgang. Die Sommerpause halbiert die Zahl der Trades (rund 55–65 statt 105–125 im Jahr), aber Trefferquote (57–58 %) und Gewinn je Trade bleiben gleich: Die Trades im Sommer sind nicht schlechter als die im Winter. Zufällige Pausen gleicher Länge landen im selben Bereich, ein Sommer-Effekt ist bei den kurzen Trades des Bots nicht zu sehen. Nebenbei bestätigt: Lange Kaufpausen kosten den Bot viel Rendite, weil er von vielen kleinen Vorteilen lebt.

## 27.11.2026 (Freitag, nachgeholt am 28.11.) · 52-Wochen-Hoch: nur nahe am Hoch kaufen

**Idee** (Freitags-Idee aus der Forschung): George & Hwang (2004, *Journal of Finance*) – wie nah eine Aktie an ihrem 52-Wochen-Hoch steht, sagt künftige Renditen besser voraus als die vergangene Rendite selbst (Anleger nehmen das alte Hoch als Anker und kaufen gute Nachrichten dort zu zögerlich). Für den Bot: ein Kauf-Signal weglassen, wenn der Schlusskurs am Signaltag unter 90 % bzw. 95 % des höchsten Kurses der letzten 252 Börsentage liegt. 2 Varianten, vorher festgelegt, je mit 6 Gegenproben (gleich viele Signale zufällig weglassen).

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,1 % / −15 % | +11,4 % / −16 % | +7,2 % / −16 % |
| 1) nur ab 90 % des 52-Wochen-Hochs | +6,2 % / −19 % | +10,5 % / −16 % | +5,1 % / −15 % |
| 2) nur ab 95 % des 52-Wochen-Hochs | +3,9 % / −16 % | +9,2 % / −15 % | +5,6 % / −11 % |

**Ergebnis:** nicht übernommen. Beide Varianten sind in allen drei Zeiträumen schlechter (−4,8 / −0,8 / −2,0 und −7,2 / −2,2 / −1,6 Punkte), und zufälliges Weglassen gleich vieler Signale war meist besser. Ein guter Teil der Gewinne des Bots kommt aus Rücksetzern und Gegenbewegungen, also gerade aus Käufen weit unter dem Hoch – der Anker-Effekt aus der Forschung (gemessen über Monate) hilft den kurzen Trades nicht.

## 24.11.2026 · Kaufen nach guten Zahlen, Marktfilter feiner, Zinsen auf das freie Geld

**Idee** (Wunsch des Besitzers: „Können wir noch irgendwas ausprobieren“, gewählt: Marktfilter feiner, Zinsen auf freies Geld, Kaufen nach guten Zahlen). 5 Tests, Vermutung, Widerlegung und Zahl der Varianten vorab in jeder Datei:
- **Kaufen nach guten Zahlen** (Post-Earnings-Drift, Bernard & Thomas 1989): Springt eine Aktie am Tag, an dem ihre Quartalszahlen wirken, um mindestens 2 ATR, kauft der Bot zur nächsten Eröffnung (Stop −3 ATR, Ziel +3 ATR). Variante 1 nur außerhalb des Abwärtsmarkts, Variante 2 in jeder Marktlage. Gegenprobe: gleich viele Käufe an zufälligen Tagen.
- **Marktfilter feiner:** Variante 1 nimmt den S&P 500 statt des Nasdaq-100 als Ampel, Variante 2 schaltet erst um, wenn der Nasdaq-100 an 2 Tagen in Folge auf der anderen Seite der 200-Tage-Linie schließt. Gegenprobe: gleich viele rote Tage in gleich langen Blöcken an zufälligen Stellen.
- **Zinsen auf das freie Geld** (Messung, keine Kaufregel): Einlagesatz der EZB minus 0,5 Punkte, nie unter 0 %, auf das Geld, das am Vorabend nicht in Aktien steckt.

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,6 % / −14 % | +11,9 % / −16 % | +7,3 % / −15 % |
| Zahlen 1: Kauf nach Sprung auf gute Zahlen, nicht im Abwärtsmarkt | +11,6 % / −14 % | +13,0 % / −15 % | +7,4 % / −16 % |
| Zahlen 2: dasselbe in jeder Marktlage | +11,1 % / −15 % | +12,9 % / −16 % | +7,5 % / −13 % |
| Ampel 1: S&P 500 statt Nasdaq-100 | +12,9 % / −12 % | +13,2 % / −15 % | +6,7 % / −15 % |
| Ampel 2: schaltet erst nach 2 Tagen um | +11,1 % / −15 % | +14,3 % / −14 % | +7,5 % / −15 % |
| Zinsen auf das freie Geld (EZB-Einlagesatz − 0,5) | +11,6 % / −14 % | +11,9 % / −16 % | +8,2 % / −14 % |

**Ergebnis:**
- **Kaufen nach guten Zahlen:** nicht übernommen. Nicht in allen drei Zeiträumen besser (+0,0 / +1,1 / +0,2 und −0,5 / +1,0 / +0,2 Punkte), Variante 1 hat 2022–2026 1,4 Punkte mehr Rückgang. Vor allem kauft die Regel kaum: je Zeitraum 0 / 4 / 2 bzw. 2 / 12 / 18 Käufe – weit unter 30, also keine Aussage. Zufällige Zusatz-Käufe waren oft genauso gut oder besser.
- **Marktfilter feiner:** nicht übernommen. S&P 500 als Ampel +1,3 / +1,2 / −0,6 Punkte, Umschalten nach 2 Tagen −0,5 / +2,3 / +0,2 – je ein Zeitraum schlechter. Zufällig verschobene Kaufpausen gleicher Länge streuten stark (2010–2014 zwischen +6,7 und +15,8 % im Jahr). Beobachtung, keine Aussage (nur 6 Ziehungen): Auch die heutige Ampel liegt mitten zwischen solchen Zufallspausen, 3 bis 4 von 6 waren je Zeitraum besser. Die Kaufregeln sind bis Ende Januar 2027 eingefroren.
- **Zinsen auf das freie Geld:** Vermutung bestätigt. Im Schnitt steckten 37 / 40 / 60 % des Geldes nicht in Aktien. Mit Zinsen +0,0 / +0,0 / +0,9 Punkte im Jahr, 2022–2026 dazu 1 Punkt weniger Rückgang; 2015–2021 waren die Zinsen negativ, da bringt es nichts. Mit dem vollen Einlagesatz +0,1 / 0,0 / +1,2 Punkte. Das ist keine Kaufregel, sondern ehrlichere Buchführung (viele Broker zahlen heute Zinsen aufs Guthaben). **Nachtrag:** Der Besitzer will das – das Papier-Depot des Bots bekommt seit der Übernahme Zinsen aufs freie Geld (ohne Nachrechnen der Zeit davor). Das Claude-Depot und der Rückblick rechnen auf seinen Wunsch bzw. für gültige Vergleiche ohne Zinsen.

## 20.11.2026 (Freitag, nachgeholt am 23.11.) · MAX-Effekt: keine „Lotto-Aktien“ kaufen

**Idee** (Freitags-Idee aus der Forschung): Bali, Cakici & Whitelaw (2011, *Journal of Financial Economics*) – Aktien mit dem größten Tagesplus im letzten Monat brachten danach im Schnitt über 1 % im Monat weniger als die mit dem kleinsten („Lotto-Aktien“, für die Anleger zu viel zahlen). Für den Bot: ein Kauf-Signal weglassen, wenn die Aktie in den letzten 21 Börsentagen einen großen Tagessprung hatte. 2 Varianten, vorher festgelegt, je mit 6 Gegenproben (gleich viele Signale zufällig weglassen).

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,6 % / −14 % | +11,9 % / −16 % | +7,3 % / −15 % |
| 1) kein Kauf nach einem Tagesplus von 10 % oder mehr | +11,9 % / −15 % | +13,2 % / −18 % | +5,4 % / −13 % |
| 2) kein Kauf nach einem Tagesplus von 3 ATR oder mehr | +10,3 % / −14 % | +13,1 % / −17 % | +6,6 % / −15 % |

**Ergebnis:** nicht übernommen. Beide Varianten sind nicht in allen drei Zeiträumen besser (+0,4 / +1,2 / −1,9 und −1,2 / +1,1 / −0,7 Punkte), Variante 1 hat 2015–2021 sogar 2 Punkte mehr Rückgang. Zufälliges Weglassen gleich vieler Signale war oft genauso gut oder besser. Der MAX-Effekt aus der Forschung (vor allem bei kleinen Aktien über einen ganzen Monat gemessen) hilft den kurzen Trades des Bots nicht.

## 18.11.2026 (Mittwoch) · Optionen: Put-Verkauf, gedeckter Call, Call statt Aktie, Put statt Short

**Idee** (Wunsch des Nutzers: „Vielleicht wäre der Handel mit Optionen wirklich noch was für dich“; er wählte alle vier vorgeschlagenen Ideen): Die Trades des Bots bleiben gleich, nur werden sie mit Optionen umgesetzt. Gerechnet wird auf denselben 8 Zufallslisten aus dem damaligen S&P 500 wie bei den Short-Tests, jeder Depot-Lauf Tag für Tag nachbewertet.

Alte Optionspreise für einzelne Aktien gibt es nicht kostenlos. Deshalb sind sie berechnet (Black-Scholes, Spread 2 %), mit zwei Annahmen für die Schwankung:
- „günstig“: die Schwankung der letzten 20 Tage ×1,0
- „teuer“: dieselbe Schwankung ×1,25

Eine Idee muss mit beiden Annahmen bestehen. Für den Put-Verkauf gibt es echte Börsendaten: den CBOE-PutWrite-Index (verkaufte Puts auf den S&P 500, ab 2007) und den US-Geldmarktzins.

| Pkt Rendite pro Jahr gegen den Bot (Mitte der 8 Listen) | 2010–2014 | 2015–2021 | 2022–2026 | Rückgang (Bot: −16 / −19 / −14 %) |
|---|---:|---:|---:|---|
| Put-Verkauf mit 100 % des freien Geldes (echte CBOE-Daten) | +3,5 | +3,0 | +2,4 | −21 / −31 / −20 % |
| Put-Verkauf mit 50 % des freien Geldes, Rest verzinst | +1,7 | +2,0 | +2,1 | −18 / −22 / −15 % |
| Gedeckter Call am Kursziel – Preise günstig | −1,0 | −0,2 | +0,7 | −19 / −22 / −14 % |
| Gedeckter Call am Kursziel – Preise teuer | +3,4 | +4,0 | +4,4 | −15 / −18 / −11 % |
| Call statt Aktie – Preise günstig / teuer | −8,7 / −15,7 | −3,9 / −10,2 | −3,5 / −8,4 | bis −42 % |
| Put statt Short – Preise günstig / teuer | −2,2 / −2,1 | −0,1 / −0,1 | 0,0 / 0,0 | −17 / −19 / −15 % |

**Ergebnis:** nicht übernommen.
- **Put-Verkauf:** Er bringt in allen Zeiträumen und auf allen 8 Listen mehr Rendite, auch mehr, als das freie Geld nur zu verzinsen. Dafür werden die Rückgänge viel größer (2015–2021 −31 statt −19 %). Das ist im Grunde mehr Aktienmarkt: Dasselbe Geld direkt im S&P 500 brachte noch mehr Rendite (+17,7 / +13,3 / +6,9 %) bei ähnlich großen Rückgängen. Die Regel „höchstens 1 Punkt mehr Rückgang“ verfehlt er deutlich – so wie früher „freies Geld im Nasdaq-100 parken“.
- **Gedeckter Call:** Hier hängt alles an den Optionspreisen. Sind Calls teuer, bringt er +3,4 bis +4,4 Punkte bei kleineren Rückgängen. Sind sie fair, bringt er nichts (−1,0 bis +0,7). Welche Annahme stimmt, lässt sich ohne echte Optionspreise nicht sagen.
- **Call statt Aktie:** Viel schlechter. Von den +0,13 R je Aktien-Trade bleiben mit dem Call +0,03 bis −0,07 R, weil Zeitwert und Spread den kleinen Vorteil der Signale auffressen.
- **Put statt Short:** Die Puts verlieren genauso viel wie die Shorts (−0,47 statt −0,48 R je Trade). Sie sind auch nicht besser als Puts an zufälligen Tagen.

Nebenbei: Freies Geld zum Geldmarktzins anzulegen bringt 2022–2026 ohne Risiko +1,5 Punkte (US-Zinsen). Das hat aber nichts mit Optionen zu tun. Details: `forschung/ergebnisse/optionen_*.md`.

**Weiter (Wunsch des Nutzers: „Ja teste“):** Ein Vorwärts-Test misst werktags während der US-Börsenzeit für jeden Kauf-Auftrag des Übungsdepots den echten Preis des Calls am Kursziel. Ab 30 Messungen zeigt `forschung/OPTIONEN_VORWAERTS.md`, ob die Annahme „günstig“ oder „teuer“ stimmt. Mit dem gemessenen Preisniveau wird der Rückblick dann nachgerechnet.

## 18.11.2026 (Mittwoch) · Shorts fair geprüft: alte Shorts, schwache Bilanzen, schlechte Nachrichten

**Idee** (Wünsche des Nutzers: „Es muss doch einen Weg geben, Shorts profitabel zu machen“ – gewählt: fairer Test mit S&P 500 und Short schwacher Bilanzen – und „wenn schlechte Nachrichten kommen, direkt shorten“): Bisher liefen alle Short-Tests mit der heutigen Watchlist, also mit späteren Gewinnern. Jetzt handelt der Bot je Zeitraum mit denselben 8 Zufallslisten aus 24 Aktien des damaligen S&P 500 wie im ehrlichen Bot-Check vom 06.11. Verglichen wird der Bot nur mit Long gegen denselben Bot mit Short-Variante, mit Gebühr und Spread.

7 Varianten waren vorher festgelegt. Eine Variante gilt nur als besser, wenn in jedem Zeitraum alles stimmt: die Mitte der 8 Listen ist besser, mindestens 6 von 8 Listen sind besser, der Rückgang ist höchstens 1 Punkt größer, es gibt mindestens 30 Shorts und sie schlägt Shorts an Zufallstagen. Schlechte Nachrichten mit Datum gibt es für zwei Arten:
- Herabstufungen durch Analysten: Daten von Yahoo, erst ab Ende 2011.
- Pflichtmeldungen an die US-Börsenaufsicht (8-K) ohne Quartalszahlen: Hier zählt eine Meldung nur, wenn die Aktie am selben Tag um mindestens 2 ATR fiel.

Für beide gilt: Eine Nachricht bis 16 Uhr New Yorker Zeit zählt für denselben Tag. Short ist immer erst zur nächsten Eröffnung.

| Pkt Rendite pro Jahr gegen den Bot nur mit Long (Mitte der 8 Listen) | 2010–2014 | 2015–2021 | 2022–2026 | Ø Ergebnis je Short |
|---|---:|---:|---:|---|
| A: die 8 alten Short-Strategien | −2,2 | −0,2 | 0,0 | −0,48 / −0,31 / −0,13 R |
| B: Short nach schlechten Zahlen, nicht im Aufwärtsmarkt | 0,0 | −0,4 | +0,2 | −0,40 / −0,25 / +0,07 R |
| C: Short nach schlechten Zahlen, jede Marktlage | −0,1 | −0,3 | 0,0 | −0,18 / −0,12 / −0,07 R |
| S1: alte Short-Signale nur bei schwacher Bilanz (Verlust oder Umsatz und Gewinn schrumpfen), nicht im Aufwärtsmarkt | −1,7 | −1,0 | −0,1 | −0,44 / −0,20 / −0,05 R |
| S2: dasselbe in jeder Marktlage | −1,8 | −0,9 | −0,2 | −0,23 / −0,17 / −0,36 R |
| N1: Short nach Herabstufung durch einen Analysten | −0,3 | +0,1 | −0,1 | −0,28 R / ab 2015 abgeschaltet |
| N2: Short nach Pflichtmeldung mit Kursrutsch | −0,4 | −0,2 | 0,0 | −0,49 / +0,01 / +0,11 R |

**Ergebnis:** nicht übernommen. Keine Variante ist in allen drei Zeiträumen besser, keine schafft auch nur die Mehrheit der Listen.
- **Shorts verlieren auch mit fairen Listen:** Die Shorts selbst verlieren fast überall Geld, nach Kosten im Schnitt −0,5 bis +0,1 R je Short, meist nicht besser als Shorts an zufälligen Tagen. Die Watchlist aus Gewinnern war also nicht der Grund.
- **Schwache Bilanzen machen es schlimmer:** Shorts nur auf schwache Bilanzen kosten 1 bis 2 Punkte im Jahr, 2015–2021 kommen 2,3 Punkte mehr Rückgang dazu. Firmen mit Verlust schwanken stark und erholen sich oft kräftig.
- **Herabstufungen:** 2010–2014 verloren diese Shorts −0,28 R je Short, bei nur 32 % Treffern. Ab 2015 kam kein einziger mehr zustande, obwohl es über 3.700 Herabstufungen gab. Die Lernregel des Bots schaltete die Strategie ab, weil ihre gedachten Trades im Tagebuch im Minus lagen.
- **Pflichtmeldung mit Kursrutsch:** Sie liegt am nächsten an null (2015–2026 +0,01 und +0,11 R). Mit 12 bis 31 Shorts je Zeitraum ist das aber zu selten für eine Aussage, und am Depot ändert es nichts.

Verbleibende Verzerrung: Zur Wahl standen nur Aktien, die heute noch im S&P 500 oder Nasdaq-100 sind. Pleitefirmen fehlen also, und das Ergebnis ist für Shorts eher zu streng. Leihgebühren sind nicht abgezogen. Details in `forschung/ergebnisse/short_fair_sp500.md`, `short_schwache_bilanz.md` und `short_schlechte_nachricht.md`.

## 17.11.2026 (Dienstag) · Shorts: nach schlechten Zahlen und Krisen-Absicherung

**Idee** (Wunsch des Nutzers: „Short reinbringen, damit er profitabel wird“): Zwei noch ungetestete Short-Ideen mit Forschung dahinter, je 2 Varianten, vorher festgelegt, je mit 6 Gegenproben. (a) Short nach schlechten Quartalszahlen (Post-Earnings-Drift, Bernard & Thomas 1989): Rutscht eine Aktie am Zahlen-Tag um mindestens 2 ATR, Short zur nächsten Eröffnung, Stop +3 ATR, Ziel −3 ATR. (b) Krisen-Absicherung: Nasdaq-100-Short über 50 % bzw. 100 % des Depots nur bei VIX über 30 und Nasdaq unter der 200-Tage-Linie.

| Pkt Rendite pro Jahr gegen den jetzigen Bot | 2010–2014 | 2015–2021 | 2022–2026 | Ergebnis |
|---|---:|---:|---:|---|
| Short nach schlechten Zahlen, nur außerhalb des Aufwärtsmarkts | −0,3 | +0,4 | +0,8 | nicht überall besser, nicht besser als Zufall |
| Short nach schlechten Zahlen, in jeder Marktlage | −0,6 | −0,4 | +0,2 | nicht überall besser |
| Krisen-Absicherung 50 % | −1,8 | −2,2 | −2,1 | schlechter, sogar größere Rückgänge (−19 / −22 / −17 % statt −17 / −17 / −15 %) |
| Krisen-Absicherung 100 % | −3,7 | −4,5 | −4,4 | deutlich schlechter (Rückgänge bis −28 %) |

**Ergebnis:** nicht übernommen. Die Shorts nach schlechten Zahlen ändern fast nichts (Zufalls-Shorts genauso gut). Die Krisen-Absicherung schadet sogar, und zwar mehr als derselbe Short an zufälligen Tagen: Wenn der VIX über 30 steht und der Nasdaq unter der 200-Tage-Linie liegt, ist der Tiefpunkt oft schon nah – die folgende Erholung (z. B. ab März 2020) frisst den Short auf. Das bestätigt die früheren Short-Tests: Bis die Abwärtsphase erkennbar ist, ist der Fall meist vorbei.

## 13.11.2026 (Freitag) · Monatswechsel-Effekt

**Idee** (Freitags-Idee aus der Forschung): McConnell & Xu (2008, *Financial Analysts Journal*) – von 1926 bis 2005 entstand fast die ganze Rendite des US-Aktienmarkts am letzten und an den ersten drei Handelstagen eines Monats (zuerst Lakonishok & Smidt 1988). Vermutung: Käufe kurz vor dem Monatswechsel laufen besser als Käufe in der Monatsmitte. 2 Varianten, vorher festgelegt, je mit 6 Gegenproben (gleich viele Signale zufällig weglassen).

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +11,5 % / −15 % | +12,0 % / −17 % | +8,3 % / −14 % |
| 1) nur an den letzten 4 Handelstagen kaufen | +9,7 % / −10 % | +6,9 % / −11 % | +3,1 % / −15 % |
| 2) an den letzten 4 und den ersten 3 Handelstagen | +10,7 % / −10 % | +9,0 % / −12 % | +2,8 % / −16 % |
| beste Gegenprobe mit Zufall (zu 1 / zu 2) | +12,4 / +12,9 % | +13,6 / +13,7 % | +9,5 / +9,2 % |

**Ergebnis:** nicht übernommen. Beide Varianten sind in allen drei Zeiträumen schlechter als der jetzige Bot (−1,8 / −5,1 / −5,2 und −0,8 / −3,1 / −5,5 Punkte) und nicht besser als zufälliges Weglassen gleich vieler Signale – 2015–2026 sogar schlechter als jede Gegenprobe. Der kleinere Rückgang 2010–2021 kommt nur daher, dass weniger Geld investiert war. Für die Signale des Bots gibt es keinen nutzbaren Monatswechsel-Effekt; dazu passt, dass eine Arbeit von 2025 den Titel „The disappearing turn-of-month effect“ trägt.

## 11.11.2026 (Mittwoch) · Day-Trader-Skill: 10 Ideen aus einem fremden Projekt

**Idee** (Wunsch des Nutzers): alles aus [github.com/Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) kontrollieren, das Prüfbare testen und einbauen, was den Bot verbessert. Von 11 Bausteinen waren 5 mit Kursen prüfbar, daraus 10 Tests, alles vorher festgelegt. Die übrigen hat der Bot schon (Stop/Ziel vorher, Größe nach Risiko), sie sind verboten (Broker für echtes Geld) oder nicht prüfbar (Kongress-Käufe: keine sauberen Daten). Details: [[Notizen/Wissen – Day-Trader-Skill]].

| Test (Pkt Rendite pro Jahr gegen den jetzigen Bot) | 2010–2014 | 2015–2021 | 2022–2026 | Ergebnis |
|---|---:|---:|---:|---|
| Bullen-Flagge als neue Strategie | +1,3 | +1,1 | +0,2 | überall besser, aber nicht besser als Zufall |
| Überverkauft (RSI 14 unter 30) | −0,1 | +0,6 | +0,9 | nicht überall besser |
| Abpraller nach Überverkauft | +0,3 | −0,6 | ±0,0 | nicht überall besser |
| 20-Tage-Schlusshoch-Ausbruch | −0,9 | −0,4 | +0,3 | nicht überall besser |
| Zurück über die 20-Tage-Linie | −1,2 | +0,8 | ±0,0 | nicht überall besser |
| Höchstens 3 Käufe am Tag | +0,9 | −1,0 | +1,4 | nicht überall besser |
| Chance-Risiko mindestens 1,0 | −2,2 | +0,2 | −0,1 | nicht überall besser |
| Zeitmaschine als Filter | −2,6 | +0,9 | +2,4 | nicht überall besser |
| Geschichte als Filter | −3,6 | −3,2 | +0,3 | deutlich schlechter |

**Tageshandel** (Ausbruch aus der Eröffnungsspanne, Stunden-Kerzen 2 Jahre und 5-Minuten-Kerzen 60 Tage): im Schnitt −0,18 bis −0,30 R je Trade nach Spread, genauso schlecht wie zufällige Einstiege zur gleichen Uhrzeit (5.440 bzw. 755 Trades).

**Ergebnis:** nichts übernommen. Die Bullen-Flagge war knapp überall besser, aber zufällige Zusatz-Käufe brachten genauso viel – der Gewinn kommt vom öfter Kaufen, nicht vom Muster. Der Tageshandel verliert nach Kosten.

## 06.11.2026 (Freitag) · Kaufzeit

**Idee** (Wunsch des Nutzers): Heute entscheidet der Bot am Abend und kauft am nächsten Tag zur Eröffnung bis zum Limit. Drei andere Kaufzeiten, vorher festgelegt; Rechnung mit der heutigen Kaufzeit exakt nachgeprüft (gleiches Ergebnis wie der Bot).

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot (Eröffnung am nächsten Tag) | +12,9 % / −13 % | +12,6 % / −17 % | +8,3 % / −15 % |
| 1) zum Schluss des Signaltags | +12,4 % / −17 % | +12,8 % / −21 % | +8,0 % / −13 % |
| 2) zum Schluss des nächsten Tages | +11,6 % / −18 % | +13,2 % / −16 % | +7,3 % / −15 % |
| 3) Eröffnung, aber nicht nach einer Lücke nach oben | +13,6 % / −14 % | +14,6 % / −17 % | +4,8 % / −18 % |
| … Gegenprobe: gleich oft zufällig auslassen (6×) | +10,1 bis +13,6 % | +10,4 bis +13,6 % | +5,9 bis +9,2 % |

**Ergebnis:** keine Kaufzeit ist überall besser – nicht übernommen. 1) −0,5 / +0,1 / −0,3 Punkte (Rückgänge größer), 2) −1,2 / +0,5 / −1,0, 3) +0,8 / +1,9 / −3,6 (2022–2026 deutlich schlechter). Variante 4 (1 Stunde nach der Eröffnung) entfiel: Stundenkerzen gibt es nur für etwa 2 Jahre, der Prüfstand rechnet 2010–2026.

## 06.11.2026 (Abend) · Ehrlicher Check 2: Watchlist nach Regel, halb Bot halb S&P 500, echte Stärke je Strategie

**Frage** (der Nutzer gab freie Hand): Alles mit Aktien, die zu Beginn des Zeitraums wirklich im S&P 500 waren. Vorher festgelegt: (1) Regel-Liste muss 7 von 8 Zufallslisten schlagen, (2) die Mischung muss mehr Rendite pro Rückgang haben als S&P 500 allein und Bot allein, (3) eine Strategie hat nur dann echten Vorteil, wenn sie in allen drei Zeiträumen zufällige Käufe mit denselben Stop- und Zielabständen schlägt.

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Bot mit 24 zufälligen damaligen Aktien (Mitte aus 8) | +12,3 % / −16 % | +4,4 % / −18 % | +3,1 % / −14 % |
| Bot mit den 24 meistgehandelten | +10,3 % / −18 % | +3,3 % / −22 % | +4,0 % / −15 % |
| Bot mit den 24 stärksten (12 Monate) | +6,2 % / −20 % | +2,8 % / −20 % | +4,0 % / −15 % |
| Halb Bot, halb S&P 500 (Mitte) | +15,4 % / −17 % | +11,3 % / −26 % | +8,0 % / −17 % |
| S&P 500 halten | +19,2 % / −21 % | +15,8 % / −33 % | +12,1 % / −23 % |

| Gedachte Trades auf Zufallslisten, Ø R nach Kosten | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Gegenbewegung ↑ | +0,13 | +0,12 | +0,05 |
| übrige 8 Strategien | +0,05 bis +0,11 | +0,02 bis +0,07 | +0,03 bis +0,06 |
| 🎲 Zufall mit Trend-Ausstieg (±3 ATR) | +0,12 | +0,06 | −0,03 |
| 🎲 Zufall mit Gegen-Ausstieg (−2,5/+2 ATR) | +0,09 | +0,05 | −0,01 |

**Ergebnis:**
- (1) Watchlist nach Regel: **besteht nicht** – meistgehandelte und stärkste Aktien liefen sogar schlechter als zufällige.
- (2) Halb Bot, halb S&P 500: **besteht nicht** – besser als der Bot allein, aber der S&P 500 allein hatte in allen drei Zeiträumen die beste Rendite pro Rückgang.
- (3) Nur **Gegenbewegung** schlug zufällige Käufe in allen drei Zeiträumen. Die anderen 8 Strategien verdienen meist nur, was jeder Kauf am steigenden Markt verdient (2010–2014 lagen fast alle unter dem Zufall). Bei 9 Strategien kann eine Glück sein – deshalb der Nachtest:

**Nachtest Gegenbewegung** (8 neue Zufallslisten, andere Aktien; vorher festgelegt):

| Mitte aus 8 neuen Listen | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Gegenbewegung, Ø R je gedachtem Trade | +0,11 | +0,10 | −0,03 |
| 🎲 Zufall mit demselben Ausstieg | +0,09 | +0,06 | −0,04 |
| Voller Bot (9 Strategien) | +12,7 % / −16 % | +4,7 % / −18 % | +2,5 % / −15 % |
| Bot nur mit Gegenbewegung | +3,4 % / −12 % | +1,5 % / −17 % | −1,1 % / −11 % |

- Gegenbewegung schlägt den Zufall auch auf neuen Aktien – aber nur knapp (+0,01 bis +0,04 R je Trade).
- Ein Bot nur mit ihr ist viel schlechter: Er handelt nur 24–42-mal im Jahr und ist meist nicht investiert. Der volle Bot verdient vor allem, weil er oft im steigenden Markt investiert ist – nicht, weil seine Käufe besser sind als zufällige.
- **Gesamtbild nach allen ehrlichen Tests:** Die Regeln des Bots sind kaum besser als zufällige Käufe mit denselben Ausstiegen. Einfach den S&P 500 zu halten hatte in allen drei Zeiträumen die beste Rendite pro Rückgang. Nicht übernommen, der Bot bleibt, wie er ist (Spielgeld, Lernprojekt).

## 06.11.2026 · Chart-Zeichnungen: Trendlinien-Regel (C), Anzeige (A), Chart-Agent (B)

**Wunsch des Nutzers:** ein Agent, der den Chart analysiert, Linien zeichnet und danach handelt. Drei Teile:

**C – Trendlinien-Ausbruch als Regel (Rückblick):** neues Kauf-Signal, wenn der Schluss eine fallende Trendlinie (durch die letzten zwei bestätigten Hochpunkte, das zweite tiefer) nach oben durchbricht, über der 200-Tage-Linie, Stop/Ziel ±3 ATR. 1 Variante, vorher festgelegt, Gegenprobe 6× Zufall.

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +13,3 % / −14 % | +11,9 % / −18 % | +7,9 % / −15 % |
| Trendlinien-Ausbruch | +12,9 % / −13 % | +12,6 % / −17 % | +8,3 % / −15 % |
| Gegenprobe Zufall (6×) | +10,9 bis +15,2 % | +10,9 bis +12,5 % | +7,0 bis +9,2 % |

**Ergebnis C:** −0,5 / +0,7 / +0,4 Punkte – nicht überall besser, mitten im Zufallsbereich. Nach den Regeln nicht übernommen – **auf ausdrücklichen Wunsch des Besitzers trotzdem als 9. Kauf-Strategie eingebaut** (06.11.2026). Sie unterliegt wie alle Strategien der Lernregel: Läuft sie schlecht, pausiert der Bot sie von selbst.

**A – Zeichnung nur anzeigen:** Zu jedem Kauf-Signal zeigt der Bot jetzt auch den nächsten Widerstand darüber (letzter Hochpunkt über dem Kurs) und die fallende Trendlinie – im Handelsplan und im Chart der Webseite (W-Linie, gestrichelte Trendlinie in der Tagesansicht). Geprüft: Die Zeichnung ist mit abgeschnittenen Kursen gleich, schaut also nicht in die Zukunft. Kauft und verkauft nicht danach.

**B – Claude-Depot als Chart-Agent (Versuch nach vorne):** Ab dem 07.11. beurteilt die tägliche Claude-Depot-Entscheidung auch das Chart-Bild und darf Signale mit dem Grund „Chart: …“ auslassen. Ein Rückblick ist bei einem KI-Agenten nicht ehrlich möglich (er kennt den späteren Kursverlauf aus dem Training), deshalb nur mit Spielgeld nach vorne. Auswertung frühestens nach 30 Trades: Claude-Depot gegen Übungsdepot.

## 06.11.2026 · Ehrlicher Bot-Check: Wie gut ist der Bot ohne Rückblick-Watchlist?

**Frage** (Folge der Nacht-Forschung): Die Watchlist ist mit dem Wissen von heute gewählt. Wie viel vom Rückblick des Bots kommt nur daher? Zu Beginn jedes Zeitraums 8-mal 24 zufällige Aktien aus dem damaligen S&P 500 (Liste github.com/fja05680/sp500), damit handelt der unveränderte Bot den ganzen Zeitraum. Keine Regeländerung, nur eine Messung.

- **Vermutung:** Mit damaligen Aktien bringt der Bot deutlich weniger als mit der heutigen Watchlist.
- **Widerlegt, wenn** er im Mittel in allen drei Zeiträumen höchstens 1 Punkt pro Jahr schlechter ist.

| Rendite pro Jahr (größter Rückgang) | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Bot mit der heutigen Watchlist | +13,3 % (−14 %) | +11,9 % (−18 %) | +8,1 % (−15 %) |
| **Bot mit 24 zufälligen damaligen S&P-500-Aktien** (Mitte aus 8) | **+11,6 % (−16 %)** | **+3,2 % (−19 %)** | **+3,3 % (−15 %)** |
| … Spanne | +7,4 bis +13,1 % | +1,5 bis +7,0 % | −0,4 bis +8,8 % |
| Dieselben zufälligen Aktien einfach halten | +22,8 % (−22 %) | +16,2 % (−38 %) | +10,9 % (−21 %) |
| Heutige Watchlist einfach halten (Rückblick!) | +28,5 % (−20 %) | +42,8 % (−32 %) | +27,7 % (−32 %) |
| S&P 500 halten | +19,2 % (−21 %) | +15,8 % (−33 %) | +12,1 % (−23 %) |
| Nasdaq-100 halten | +22,9 % (−20 %) | +23,3 % (−31 %) | +13,0 % (−30 %) |

Schnitt je Trade: mit der Watchlist +0,15 / +0,13 / +0,10 R, mit damaligen Aktien +0,14 / +0,04 / +0,05 R.

**Ergebnis: Vermutung bestätigt** (−1,7 / −8,7 / −4,8 Punkte pro Jahr).
- Seit 2015 kommt der größte Teil des Rückblicks von der Watchlist, nicht von den Regeln. Ohne sie bleiben 3 % im Jahr, je Trade fast nichts (+0,04 bis +0,05 R).
- Dieselben Aktien einfach zu halten brachte überall deutlich mehr (+11 bis +23 %), allerdings mit größeren Rückgängen. Auch die Rendite pro Rückgang war beim einfachen Halten des S&P 500 in allen drei Zeiträumen besser als beim Bot.
- 2010–2014 lief der Bot auch mit damaligen Aktien ordentlich (+11,6 %) – ein kleiner echter Vorteil der Regeln ist möglich, aber unsicher.
- Verbleibende Verzerrung: Aktien, die seitdem aus dem Index geflogen sind, fehlen in der Auswahl. Das wahre Ergebnis ist eher noch etwas schlechter.

## 05.11.2026 (Nacht) · Eigene Monats-Depots: Momentum, Branchen, Trend, ruhige Aktien

**Idee** (Wunsch des Nutzers: „eine Strategie finden, die wirklich funktioniert“): nicht den Swing-Bot umbauen, sondern eine andere Art Strategie – einmal im Monat umschichten. Neu im Prüfstand: „eigene Depots“ (`forschung/rotation.py`), in Euro, mit Spread, Entscheidung am Monatsende, Handel am nächsten Morgen.

- **Vermutung:** Eine Monats-Regel bringt in allen drei Zeiträumen mehr Rendite pro Rückgang als der Swing-Bot und schlägt zufällig gewählte Aktien.
- **Widerlegt, wenn** in einem Zeitraum weniger Rendite pro Rückgang als der Bot, tiefer gefallen als der Nasdaq-100 beim Halten oder mehr als 1 von 20 Zufallsdepots gleich gut.
- **Varianten:** 7, vor dem Rechnen festgelegt, dazu 4 Nachtests mit Stichtag (Bereinigung, keine neue Idee).

| Rendite pro Jahr (größter Rückgang) | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Swing-Bot (jetzt) | +13,3 % (−14 %) | +11,9 % (−18 %) | +7,7 % (−15 %) |
| Nasdaq-100 einfach halten | +22,9 % (−20 %) | +23,3 % (−31 %) | +12,8 % (−30 %) |
| S&P 500 einfach halten | +19,2 % (−21 %) | +15,8 % (−33 %) | +11,8 % (−23 %) |
| Momentum 12 Monate, 10 Aktien – heutige Aktienliste | +38,8 % (−23 %) | +25,7 % (−34 %) | +46,1 % (−38 %) |
| … **mit Stichtag** (nur Aktien, die damals im S&P 500 waren) | +25,6 % (−25 %) | +7,7 % (−33 %) | +9,1 % (−36 %) |
| Momentum 6 Monate, 10 Aktien – mit Stichtag | +21,1 % (−35 %) | +14,7 % (−30 %) | +9,2 % (−37 %) |
| Momentum 12 Monate, 20 Aktien – mit Stichtag | +18,6 % (−25 %) | +9,6 % (−29 %) | +5,7 % (−34 %) |
| Kombi halb Bot, halb Momentum – mit Stichtag | +19,7 % (−19 %) | +9,4 % (−20 %) | +8,1 % (−22 %) |
| Branchen-Rotation (3 stärkste Branchen-ETFs) | +14,9 % (−23 %) | +6,8 % (−21 %) | +8,0 % (−18 %) |
| Nasdaq-100 nur über der 200-Tage-Linie | +18,0 % (−20 %) | +16,7 % (−31 %) | +12,5 % (−17 %) |
| Ruhige Aktien (20 mit der geringsten Schwankung) | +14,6 % (−12 %) | +9,9 % (−17 %) | +5,9 % (−13 %) |

**Ergebnis:** keine Strategie besteht – nicht übernommen.
- **Die große Lehre:** Mit der heutigen Aktienliste sah Momentum riesig aus (+26 bis +46 % im Jahr, besser als 20 von 20 Zufallsdepots). Das war eine Verzerrung: Aktien wie Palantir, Super Micro oder AppLovin kamen erst *wegen* ihres Anstiegs in den S&P 500 – Momentum kauft rückblickend genau sie. Zählt jede Aktie nur, solange sie wirklich im Index war (Liste github.com/fja05680/sp500), bleiben +8 bis +26 % – weniger als den Nasdaq-100 einfach zu halten, bei tieferen Rückgängen.
- Momentum 6 Monate schlug auch mit Stichtag in allen drei Zeiträumen 19 von 20 Zufallsdepots: ein echter, aber kleiner Auswahl-Vorteil – zu klein gegen die Rückgänge von 30–37 %.
- Branchen-Rotation, Trendfilter und ruhige Aktien waren nirgends überall besser als der Bot.
- **Warnung für alle Rückblicke:** Auch die Watchlist des Bots ist mit heutigem Wissen gewählt. Sein Rückblick (+8 bis +13 %) ist vermutlich ebenfalls etwas zu gut.

## 05.11.2026 · Boden-Kauf (neues Kauf-Signal)

**Idee** (Wunsch des Nutzers): Der Bot darf zusätzlich am Boden kaufen, nicht nur filtern. Neue Strategie „Boden-Abpraller ↑“: Das Tagestief berührt ein bestätigtes Wendetief (höchstens 0,25 ATR darüber oder 0,5 ATR darunter), der Schluss liegt wieder darüber und in der oberen Hälfte der Kerze, Kurs über der 200-Tage-Linie, Markt im Aufwärtstrend. Stop 0,5 ATR unter dem Boden (mindestens 1 ATR), Ziel +2 ATR. Gegenprobe: gleich viele Käufe an zufälligen Tagen über der 200-Tage-Linie mit denselben Stop-Abständen (6-mal). Gerechnet bei GitHub.

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +13,3 % / −14 % | +11,9 % / −18 % | +7,7 % / −15 % |
| a) jede Unterstützung (1 Grund) | +13,2 % / −13 % | +11,3 % / −20 % | +6,6 % / −20 % |
| … Gegenprobe Zufall (6-mal) | +13,1 bis +16,6 % | +12,2 bis +14,2 % | +4,3 bis +7,8 % |
| b) nur starke Zone (mind. 2 Gründe: Doppel-Tief, großes Wendetief, runde Zahl) | +12,7 % / −13 % | +10,6 % / −18 % | +7,7 % / −17 % |
| … Gegenprobe Zufall (6-mal) | +10,0 bis +14,2 % | +10,1 bis +14,3 % | +8,0 bis +9,1 % |

**Ergebnis:** beide nicht besser – nicht übernommen.
- a) −0,1 / −0,6 / −1,1 Punkte, 2022–2026 Rückgang −20 % statt −15 %.
- b) −0,6 / −1,3 / ±0 Punkte.
- Zufällige Zusatz-Käufe waren meist genauso gut oder besser: Das Berühren des Bodens bringt keinen eigenen Vorteil. Der Boden bleibt nur Anzeige.

## 04.11.2026 · Boden-Regeln

**Idee** (Wunsch des Nutzers): Der Bot soll auf den Boden achten, also auf das letzte Wendetief unter dem Kurs (tiefer als je 5 Tage davor und danach, erst 5 Tage später bekannt). Vier Regeln, gerechnet bei GitHub (Watchlist dort, 0 € Gebühr, 7 Positionen):

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +13,3 % / −14 % | +11,9 % / −18 % | +7,9 % / −16 % |
| a) Stop 0,5 ATR unter den Boden | +9,4 % / −23 % | +13,9 % / −14 % | +9,5 % / −18 % |
| b) nur kaufen, wenn höchstens 1,5 ATR über dem Boden | +6,8 % / −10 % | +7,2 % / −16 % | +4,9 % / −10 % |
| … Gegenprobe: gleich viele zufällig auslassen (6-mal) | +3,2 bis +8,9 % | +7,5 bis +12,1 % | +3,2 bis +7,3 % |
| c) nicht kaufen, wenn der Boden gerade gebrochen ist | +13,2 % / −14 % | +13,3 % / −15 % | +7,3 % / −15 % |
| … Gegenprobe (6-mal) | +10,4 bis +14,9 % | +12,6 bis +14,4 % | +4,9 bis +8,1 % |
| d) Ziel am nächsten Widerstand | +6,7 % / −23 % | +13,3 % / −20 % | +12,1 % / −17 % |

**Ergebnis:** keine Regel ist überall besser – nicht übernommen.
- a) und d) helfen 2015–2026, kosten aber 2010–2014 4 bzw. 7 Punkte und machen dort den größten Rückgang deutlich größer (−23 % statt −14 %).
- b) lässt viele gute Trades weg: Rückgänge kleiner, aber 3 bis 6,5 Punkte weniger Rendite – nicht besser als zufälliges Auslassen.
- c) ändert kaum etwas und liegt im Bereich des Zufalls.

**Lehre:** Der Boden ist eine gute Orientierung zum Anschauen, als feste Regel bringt er dem Bot nichts. Die Anzeige im Bericht und auf der Webseite bleibt (nur Info).

## 03.11.2026 · Kosten-Filter und „70–80 % Treffer“

**Kosten-Filter** (Wunsch des Nutzers): nur Signale kaufen, deren Ziel mindestens 3 % bzw. 5 % über dem Kurs liegt. Dann frisst der Spread (zusammen etwa 0,2 % je Trade, Ordergebühr seit heute 0 €) höchstens rund 7 % bzw. 4 % des geplanten Gewinns. Gerechnet bei GitHub mit der Watchlist dort; Ergebnisse: `forschung/ergebnisse/kosten_filter_3.md` und `kosten_filter_5.md`.

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot (0 € Gebühr) | +13,2 % / −15 % | +13,3 % / −17 % | +8,0 % / −14 % |
| Ziel mindestens 3 % | +12,3 % / −18 % | +13,8 % / −16 % | +8,4 % / −14 % |
| Ziel mindestens 5 % | +10,1 % / −17 % | +12,2 % / −17 % | +6,4 % / −15 % |
| Gegenprobe: gleich viele zufällig auslassen (3 %, 6-mal) | +11,5 bis +13,4 % | +12,3 bis +14,0 % | +6,2 bis +8,6 % |

**Ergebnis:** nicht übernommen. Signale mit kleinem Ziel liefen nicht schlechter als die anderen; mit 0 € Gebühr ist der Spread zu klein, als dass ein Filter etwas bringt.

**70–80 % Treffer** (Frage des Nutzers): Ziel näher an den Einstieg gelegt, echter Bot auf der Watchlist (mit 1 € Gebühr und 0,1 % Spread).

| | Treffer | Rendite pro Jahr (2010–14 / 2015–21 / 2022–26) |
|---|---:|---|
| Bot wie heute | 56–58 % | +9,2 / +10,5 / +7,0 % |
| Ziel halb so weit | 65–67 % | +5,6 / +5,1 / +3,5 % |
| Ziel ein Drittel so weit | 71–73 % | +1,5 / −2,6 / +0,5 % |
| Ziel ein Viertel so weit | 75–79 % | +4,0 / −1,5 / +2,2 % |
| Ziel ein Drittel, ohne Kosten | 72–74 % | +10,3 / +10,3 / +8,6 % |

**Lehre:** Die Trefferquote ist eine Einstellung, kein Können. Ein näheres Ziel wird öfter erreicht, bringt aber weniger – ohne Kosten bleibt es gleich, mit Kosten wird es schlechter. Es zählt der Gewinn je Trade nach Kosten, nicht wie oft der Bot gewinnt. Dazu: Ohne Gebühr und Spread brächte der Bot +16,2 / +15,1 / +10,3 % statt +9,2 / +10,5 / +7,0 % – deshalb rechnet er seit dem 03.11. mit 0 € Ordergebühr (wie beim Broker des Nutzers).

## 02.11.2026 · Lernmodell: klarere Frage und ein Modell je Strategie

**Idee:** Das Lernmodell fragt bisher nur „Gewinn ja oder nein?“. Geprüft wurden drei andere Fragen, jeweils Walk-forward (jeden Monat neu gelernt, nur mit Trades, deren Ergebnis vorher feststand). Der Bot kauft dann bei mehr Signalen als Plätzen die beste Punktzahl zuerst:
- **Höhe von R:** Wie viel bringt der Trade, statt nur ob er Gewinn macht.
- **Ziel vor Stop:** Erreicht der Trade sein Ziel, bevor der Stop greift?
- **Ein Modell je Strategie:** Jede der 8 Kauf-Strategien bekommt ein eigenes Modell.

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +9,2 % / −17 % | +10,5 % / −17 % | +7,0 % / −16 % |
| Bisheriges Modell, beste zuerst | +6,1 % / −19 % | +14,6 % / −16 % | +10,1 % / −18 % |
| Höhe von R, beste zuerst | +9,9 % / −13 % | +14,8 % / −13 % | +9,8 % / −14 % |
| Ziel vor Stop, beste zuerst | +9,5 % / −14 % | +12,9 % / −15 % | +10,0 % / −16 % |
| Ein Modell je Strategie, beste zuerst | +7,1 % / −16 % | +14,1 % / −17 % | +7,3 % / −11 % |
| **Gegenprobe: zufällige Punktzahl (6-mal)** | **+4,8 bis +8,8 %** | **+7,2 bis +15,3 %** | **+4,7 bis +11,6 %** |

- **Trennschärfe** (0,50 = Münzwurf): bisher 0,506 · Höhe von R 0,499 · Ziel vor Stop 0,517 · je Strategie 0,507. Das beste Fünftel der Punktzahlen lief bei keiner Frage besser als das schlechteste.
- **„Höhe von R“ sieht im Bot gut aus:** In allen drei Zeiträumen mehr Rendite und kleinere Rückgänge als der jetzige Bot. Aber eine ganz zufällige Punktzahl schaffte 2015–2021 und 2022–2026 teils genauso viel. Allein die zufällige Reihenfolge verschiebt die Rendite hier um bis zu 8 Punkte.
- **Ergebnis:** nicht übernommen, weil nicht besser als Zufall. Auffällig bleibt, dass die Rückgänge mit „Höhe von R“ in allen drei Zeiträumen kleiner waren (−13 bis −14 % statt −16 bis −17 %), meist auch kleiner als bei den Zufalls-Punktzahlen. Kandidat für das Experimentier-Depot, wenn der Lern-Lauf diese Punktzahl einmal mitrechnet.

## 30.10.2026 · Tagesbremse nach einem schlechten Tag

**Anlass:** Das Übungsdepot verlor an einem Tag 211 € (−2,1 %). Frage: Kann der Bot solche Tage vermeiden?

| Rendite pro Jahr / größter Rückgang | 2010–2014 | 2015–2021 | 2022–2026 |
|---|---:|---:|---:|
| Jetziger Bot | +9,2 % / −17 % | +10,5 % / −17 % | +7,0 % / −16 % |
| … Tage mit −2 % oder schlimmer, pro Jahr | 3,7 | 4,6 | 1,8 |
| Nach −2 %-Tag 1 Tag nichts kaufen | +8,3 % / −18 % | +10,5 % / −17 % | +6,9 % / −16 % |
| Nach −2 %-Tag 3 Tage nichts kaufen | +9,1 % / −18 % | +11,7 % / −15 % | +6,2 % / −16 % |
| Nach −2 %-Tag alles verkaufen | +7,5 % / −16 % | +8,8 % / −15 % | +5,1 % / −14 % |
| Nach −1,5 %-Tag alles verkaufen | +5,5 % / −20 % | +6,5 % / −19 % | +5,3 % / −14 % |
| Risiko 0,75 % statt 1 % je Trade | +6,6 % / −14 % | +7,8 % / −13 % | +5,3 % / −12 % |
| … Tage mit −2 % oder schlimmer, pro Jahr | 0,6 | 2,0 | 0,2 |

**Ergebnis:** nicht übernommen.
- Tage mit −2 % sind normal (2- bis 5-mal pro Jahr). Eine Bremse greift erst, wenn der Tag schon passiert ist, und kostet dann nur Rendite.
- Nur kleinere Positionen machen solche Tage seltener. 0,75 % Risiko kostet aber etwa 2 bis 3 Punkte Rendite im Jahr. Das ist eine Frage des Geschmacks, keine bessere Regel. Einstellbar über die Variable `RISIKO` bei GitHub.
