# 🧠 Lernmodell des Swing-Bots

Stand: 02.01.2027 04:36 Uhr · Kurse bis 31.12.2026 · 524 Aktien (S&P 500, Nasdaq-100 und Watchlist)

> Der Bot lernt hier aus jedem Trade – auch aus den nur gedachten: Jedes Kauf-Signal jeder Aktie wird nach seinen Regeln durchgespielt, jeder Verlust bekommt Gründe, und ein Lernmodell lernt jeden Monat neu, welche Signale gut laufen. **Die Kaufregeln ändern sich dadurch noch nicht** – der Bot zeigt die Punktzahl nur an. Nach der Punktzahl kauft er erst, wenn der [Rückblick](RUECKBLICK.md) zeigt, dass es besser ist, und du Ja sagst.

## ⚠️ Daten

- ⚠️ Quartalszahlen-Termine fehlen für 1 Aktien (z. B. ANT).
- ⚠️ Die Kurse vom 01.01.2027 fehlen noch (Yahoo liefert manchmal erst später, oder es war ein US-Feiertag). Gerechnet wurde bis 31.12.2026; der nächste Lauf holt sie nach.
- ⚠️ Ohne Quartalszahlen-Termine: 1 Aktien (z. B. ANT) – die Regel „vor Quartalszahlen raus“ fehlt dort.

## 📋 Kauf-Signale vom 31.12.2026 mit Punktzahl

Punktzahl = vom Modell geschätzte Chance, dass der Trade im Plus endet. Rang = besser als so viel Prozent der Signale der 12 Monate davor. ✅ = unter den besten 30 % (Kauf-Schwelle diesen Monat: 57 %).

**Deine Watchlist** (nur aus ihr kauft der Bot):

| Aktie | Strategie | Punktzahl | Rang | |
|---|---|---:|---:|---|
| AMD | RSI-2-Rücksetzer | 63 % | 89 | ✅ |
| COST | Rücksetzer | 57 % | 68 | – |
| AAPL | RSI-2-Rücksetzer | 52 % | 39 | – |
| NFLX | Rücksetzer | 50 % | 27 | – |
| META | RSI-2-Rücksetzer | 49 % | 21 | – |
| AMZN | RSI-2-Rücksetzer | 48 % | 16 | – |
| TSLA | Rücksetzer | 45 % | 8 | – |
| SE | Rücksetzer | 44 % | 6 | – |

**Ganzer Markt – die 15 besten von 134 Signalen** (nur zum Lernen und Vergleichen):

| Aktie | Strategie | Punktzahl | Rang | |
|---|---|---:|---:|---|
| ED | RSI-2-Rücksetzer | 64 % | 92 | ✅ |
| AMD | RSI-2-Rücksetzer | 63 % | 89 | ✅ |
| DUK | RSI-2-Rücksetzer | 63 % | 89 | ✅ |
| WEC | RSI-2-Rücksetzer | 63 % | 89 | ✅ |
| ES | RSI-2-Rücksetzer | 61 % | 85 | ✅ |
| D | RSI-2-Rücksetzer | 61 % | 84 | ✅ |
| KIM | RSI-2-Rücksetzer | 60 % | 83 | ✅ |
| EXR | RSI-2-Rücksetzer | 59 % | 80 | ✅ |
| BE | Rücksetzer | 59 % | 77 | ✅ |
| HPE | Rücksetzer | 58 % | 77 | ✅ |
| SPG | RSI-2-Rücksetzer | 58 % | 75 | ✅ |
| UDR | RSI-2-Rücksetzer | 58 % | 75 | ✅ |
| EVRG | RSI-2-Rücksetzer | 58 % | 75 | ✅ |
| VMRK | RSI-2-Rücksetzer | 58 % | 74 | ✅ |
| PSA | RSI-2-Rücksetzer | 58 % | 74 | ✅ |

## 🧠 Was das Modell gelernt hat

Modell für 2026-12: trainiert am Monatsanfang mit **482.625 abgeschlossenen gedachten Trades** (alle Kauf-Signale aller Aktien seit 2008, Ergebnis bekannt bis 2026-11-30).

**Trennt es gute von schlechten Signalen?** Letzte 12 Monate (24061 gedachte Trades, jeder Monat mit dem Modell, das damals galt – also ohne Blick in die Zukunft):

| Punktzahl | Trefferquote | Ø Ergebnis |
|---|---:|---:|
| bestes Fünftel | 52 % | -0,01 R |
| 2. Fünftel | 51 % | -0,02 R |
| Mitte | 50 % | -0,01 R |
| 4. Fünftel | 53 % | +0,03 R |
| schlechtestes Fünftel | 48 % | -0,04 R |

Trennschärfe (AUC): 0,51 – 0,50 wäre Münzwurf, ab etwa 0,55 ist es für Börsenkurse brauchbar.

**Worauf es am meisten achtet** (Modell bis 2025-12-01, geprüft an den 12 Monaten danach: Wie viel schlechter wird die Vorhersage, wenn man das Merkmal durcheinanderwürfelt?):

| Merkmal | Wichtigkeit | Richtung |
|---|---|---|
| Anteil Aktien über 50-Tage-Linie | ████████ | je niedriger, desto besser |
| Chance/Risiko | ███ | je niedriger, desto besser |
| Markt 1 Monat | ███ | je niedriger, desto besser |
| Branche über 50-Tage-Linie | ██ | je niedriger, desto besser |
| Momentum 12 Monate ohne letzten Monat | ██ | wirkt nur zusammen mit anderen Merkmalen |
| Tage bis zu den Quartalszahlen | █ | wirkt nur zusammen mit anderen Merkmalen |
| Stärke gegenüber dem S&P 500 (3 Monate) | █ | wirkt nur zusammen mit anderen Merkmalen |
| schon gelaufen (vom 10-Tage-Tief) | █ | je niedriger, desto besser |
| Stärke der Branche (1 Monat) | █ | wirkt nur zusammen mit anderen Merkmalen |
| Markt 1 Woche | █ | wirkt nur zusammen mit anderen Merkmalen |
| Momentum 12 Monate | █ | wirkt nur zusammen mit anderen Merkmalen |
| Umsatzwachstum | █ | wirkt nur zusammen mit anderen Merkmalen |

## 🔎 Häufigste Fehler

Alle gedachten Trades der letzten 12 Monate: 25231 Signale, davon verloren 49 %. Von den 7163 Signalen mit ✅ verloren 49 %. Lernt das Modell aus den Fehlern, kommen sie bei ✅ seltener vor:

| Warum verloren? | bei allen Signalen | bei ✅ |
|---|---:|---:|
| Branche schwach | 14 % | 16 % |
| Zeitstopp ohne Schwung | 14 % | 14 % |
| Absturz des Gesamtmarkts | 10 % | 8 % ↓ |
| Quartalszahlen | 10 % | 6 % ↓ |
| Normales Auf und Ab (kein besonderer Grund) | 9 % | 11 % ↑ |
| Stop zu eng (Kurs war danach schnell wieder über dem Einstieg) | 4 % | 5 % ↑ |
| Signal zu spät (Aktie war schon weit gelaufen) | 4 % | 2 % ↓ |
| Kurslücke unter den Stop (über Nacht) | 3 % | 4 % ↑ |
| Plötzlicher Einbruch nur dieser Aktie (vermutlich eine Nachricht) | 1 % | 1 % ↓ |

Anteil an allen Trades; ein Trade kann mehrere Gründe haben. ↓ = das Modell meidet diesen Fehler deutlich, ↑ = es tappt öfter hinein.

## 📒 Fehler-Analyse der Trades im Übungsdepot

| Aktie | Kauf | Verkauf | Ergebnis | Verkauft wegen | Warum verloren? |
|---|---|---|---:|---|---|
| XOM | 06.11.26 | 04.12.26 | +0,35 R | Zeitstopp | – |
| AMZN | 06.11.26 | 04.12.26 | +0,14 R | Zeitstopp | – |
| COST | 06.11.26 | 25.11.26 | +1,86 R | Ziel | – |
| JPM | 30.10.26 | 18.11.26 | -0,75 R | Stop | Absturz des Gesamtmarkts |
| MSFT | 05.11.26 | 17.11.26 | -0,76 R | Stop | Absturz des Gesamtmarkts, Branche schwach |
| INTU | 21.10.26 | 17.11.26 | -0,33 R | Zeitstopp | Absturz des Gesamtmarkts, Branche schwach, Zeitstopp ohne Schwung |
| SOFI | 29.10.26 | 16.11.26 | -0,93 R | Stop | Absturz des Gesamtmarkts, Signal zu spät (Aktie war schon weit gelaufen) |
| MSFT | 03.11.26 | 04.11.26 | +0,96 R | Ziel (Kurslücke) | – |
| XOM | 02.11.26 | 04.11.26 | -1,24 R | Stop (Kurslücke) | Kurslücke unter den Stop (über Nacht), Branche schwach, Quartalszahlen |
| HIMS | 21.10.26 | 02.11.26 | -0,98 R | Stop | Normales Auf und Ab (kein besonderer Grund) |
| AAPL | 21.10.26 | 30.10.26 | +0,57 R | vor Quartalszahlen | – |
| NOW | 21.10.26 | 28.10.26 | +0,09 R | vor Quartalszahlen | – |
| LLY | 21.10.26 | 28.10.26 | +0,47 R | vor Quartalszahlen | – |

## Ehrlich bleiben

- **Bilanzdaten** (Bewertung, Wachstum, Qualität) kommen von der SEC mit dem Tag der Veröffentlichung; das Modell sieht jede Zahl erst ab dem Tag danach. Vor 2009 gibt es sie nicht, und Firmen ohne US-Bilanz haben keine.
- **Überlebens-Verzerrung:** Die Aktienliste ist die von heute. Firmen, die früher pleite gingen oder aus dem Index flogen, fehlen beim Lernen und im Rückblick – beides sieht dadurch etwas zu gut aus.
- **Nur Papier.** Kein echtes Geld, keine Anlageberatung.

