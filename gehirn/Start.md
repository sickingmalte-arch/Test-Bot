---
typ: "start"
---
%% BOT-ANFANG – diesen Teil schreibt der Bot bei jedem Lauf neu. %%
# 🧠 Gehirn des Swing-Bots

Stand: Kurse bis Fr 18.12.2026 · Simulation mit Spielgeld, keine Anlageberatung.

```mermaid
flowchart TB
  kurse["📈 Kurse<br/>24 Aktien"]
  termine["📅 Quartalszahlen<br/>24 Termine"]
  markt["🔴 Markt<br/>Nasdaq-100 unter der<br/>200-Tage-Linie: kein Kauf"]
  regeln["📝 Meine Regeln<br/>nichts gesperrt"]
  subgraph KERN["🧠 9 Strategien · 5 aktiv"]
    direction TB
    s0["✅ Ausbruch ↑<br/>Ø -0,09 R"]
    s1["⏸ RSI-2-Rücksetzer ↑<br/>Ø -0,13 R"]
    s2["✅ Gegenbewegung ↑<br/>Ø +0,23 R"]
    s3["⏸ MACD-Wende ↑<br/>Ø -0,12 R"]
    s4["⏸ Rücksetzer ↑<br/>Ø -0,11 R"]
    s5["✅ Squeeze-Ausbruch ↑<br/>Ø +0,15 R"]
    s6["✅ EMA-Kreuz ↑<br/>Ø -0,02 R"]
    s7["✅ ATR-Ausbruch ↑<br/>Ø -0,07 R"]
    s8["⏸ Trendlinien-Ausbruch ↑<br/>Ø -0,16 R"]
    s0 ~~~ s5
    s1 ~~~ s6
    s2 ~~~ s7
    s3 ~~~ s8
  end
  tb["📓 Tagebuch<br/>3.376 gedachte Trades"]
  sig["🎯 Signale heute<br/>4 kaufen · 1 warten"]
  depot["📒 Übungsdepot<br/>9.823 € (-1,8 %)<br/>0 offen"]
  lehren["🎓 Lehren<br/>13 abgeschlossene Trades"]
  kurse --> KERN
  termine -->|Sperre| KERN
  markt -->|Filter| KERN
  regeln --> KERN
  KERN -->|denkt mit| tb
  tb -->|Lernregel: 4 pausiert| KERN
  KERN --> sig
  sig -->|kauft zur Eröffnung| depot
  depot --> lehren
  classDef ein fill:#0f2742,stroke:#3987e5,color:#e6edf3
  classDef rot fill:#3d1414,stroke:#f47067,color:#e6edf3
  classDef aktiv fill:#0d3320,stroke:#3fb950,color:#e6edf3
  classDef pausiert fill:#3b2e0a,stroke:#fab219,color:#e6edf3
  classDef aus fill:#22272e,stroke:#6e7681,color:#9ba7b4
  classDef aus2 fill:#2a1846,stroke:#a371f7,color:#e6edf3
  class kurse,termine,regeln ein
  class markt rot
  class tb,sig,depot,lehren aus2
  class s0,s2,s5,s6,s7 aktiv
  class s1,s3,s4,s8 pausiert
  style KERN fill:#0b1016,stroke:#3987e5,color:#e6edf3
```

> [!example] 🔬 [[Notizen/Was der Bot schon weiß|Was der Bot schon weiß]]
> Alle geprüften Ideen auf einen Blick: was übernommen wurde, was nicht und warum.

> [!info]- So funktioniert das Gehirn (antippen zum Aufklappen)
> - Der Bot schreibt nach jedem Lauf: die **Tagesnotiz**, den **Wochenrückblick**, eine Notiz zu **jedem abgeschlossenen Trade** mit dem, was er daraus lernt, und je eine Seite pro **Strategie** und **Aktie**.
> - Er **liest [[Meine Regeln]]**: Dort kannst du Aktien sperren und Strategien ausschalten (Kästchen anhaken, dann hochladen – siehe Anleitung).
> - **Eigene Gedanken** schreibst du am besten in die Trade-Notizen (unter „Meine Gedanken“) oder in eigene Notizen im Ordner `gehirn/Notizen` – die ändert der Bot nie. Die übrigen Seiten schreibt er bei jedem Lauf neu.

## Heute: [[Tage/2026-12-18]] · Diese Woche: [[Wochen/2026-W51|Woche 51]]

- Signale: [[Aktien/AMZN|AMZN]] (🟢 KAUFEN), [[Aktien/META|META]] (🟢 KAUFEN), [[Aktien/AMD|AMD]] (🟢 KAUFEN), [[Aktien/PLTR|PLTR]] (🟢 KAUFEN)
- 🔴 Markt: Nasdaq-100 (QQQ) schloss am Do 17.12. unter seiner 200-Tage-Linie (Marktfilter aus, --ohne-marktfilter).

## Übungsdepot

- 9.822,83 € (-1,8 % seit 2026-10-20) · 0 offen · 13 Trades · Ø -0,04 R · Treffer 54 %
- Letzte Trades: [[Trades/2026-11-06 XOM RSI-2-Rücksetzer Long|XOM +0,4 R]], [[Trades/2026-11-06 AMZN EMA-Kreuz Long|AMZN +0,1 R]], [[Trades/2026-11-06 COST Ausbruch Long|COST +1,9 R]], [[Trades/2026-10-30 JPM Squeeze-Ausbruch Long|JPM -0,7 R]], [[Trades/2026-11-05 MSFT Ausbruch Long|MSFT -0,8 R]]
- Rückblick 12 Monate: +0,2 % (alle Aktien kaufen und halten: +0,7 %)

## Was der Bot gelernt hat → [[Lehren]]

- ✅ aktiv: [[Strategien/Ausbruch Long|Ausbruch ↑]], [[Strategien/Gegenbewegung Long|Gegenbewegung ↑]], [[Strategien/Squeeze-Ausbruch Long|Squeeze-Ausbruch ↑]], [[Strategien/EMA-Kreuz Long|EMA-Kreuz ↑]], [[Strategien/ATR-Ausbruch Long|ATR-Ausbruch ↑]]
- ⏸ pausiert: [[Strategien/RSI-2-Rücksetzer Long|RSI-2-Rücksetzer ↑]], [[Strategien/MACD-Wende Long|MACD-Wende ↑]], [[Strategien/Rücksetzer Long|Rücksetzer ↑]], [[Strategien/Trendlinien-Ausbruch Long|Trendlinien-Ausbruch ↑]]
- – Short ausgeschaltet: [[Strategien/Abbruch Short|Abbruch ↓]], [[Strategien/RSI-2-Übertreibung Short|RSI-2-Übertreibung ↓]], [[Strategien/Rückfall Short|Rückfall ↓]], [[Strategien/MACD-Wende Short|MACD-Wende ↓]], [[Strategien/Erholung Short|Erholung ↓]], [[Strategien/Squeeze-Abbruch Short|Squeeze-Abbruch ↓]], [[Strategien/EMA-Kreuz Short|EMA-Kreuz ↓]], [[Strategien/ATR-Abbruch Short|ATR-Abbruch ↓]]

## Deine Regeln → [[Meine Regeln]]

- Gesperrte Aktien: keine
- Ausgeschaltete Strategien: keine

## Aktien

[[Aktien/SE|SE]] · [[Aktien/HIMS|HIMS]] · [[Aktien/NOW|NOW]] · [[Aktien/INTU|INTU]] · [[Aktien/CRWV|CRWV]] · [[Aktien/NBIS|NBIS]] · [[Aktien/MELI|MELI]] · [[Aktien/IREN|IREN]] · [[Aktien/NFLX|NFLX]] · [[Aktien/AAPL|AAPL]] · [[Aktien/ASTS|ASTS]] · [[Aktien/SOFI|SOFI]] · [[Aktien/NVDA|NVDA]] · [[Aktien/MSFT|MSFT]] · [[Aktien/AMZN|AMZN]] · [[Aktien/META|META]] · [[Aktien/GOOGL|GOOGL]] · [[Aktien/TSLA|TSLA]] · [[Aktien/AMD|AMD]] · [[Aktien/PLTR|PLTR]] · [[Aktien/JPM|JPM]] · [[Aktien/LLY|LLY]] · [[Aktien/XOM|XOM]] · [[Aktien/COST|COST]]

## Notizen

[[Notizen/Forschung – Tagebuch|Forschung – Tagebuch]] · [[Notizen/Gelernt aus dem Optionsskript|Gelernt aus dem Optionsskript]] · [[Notizen/Gelernt – Hebel und 4-Stunden-Kerzen|Gelernt – Hebel und 4-Stunden-Kerzen]] · [[Notizen/Gelernt – Lernmodell und Fehler-Analyse|Gelernt – Lernmodell und Fehler-Analyse]] · [[Notizen/Gelernt – Muster und Lehrbücher|Gelernt – Muster und Lehrbücher]] · [[Notizen/Gelernt – Nachkaufen, Teilverkauf und 15-Minuten-Chart|Gelernt – Nachkaufen, Teilverkauf und 15-Minuten-Chart]] · [[Notizen/Gelernt – Stop nachziehen und absichern|Gelernt – Stop nachziehen und absichern]] · [[Notizen/Was der Bot schon weiß|Was der Bot schon weiß]] · [[Notizen/Wissen – Day-Trader-Skill|Wissen – Day-Trader-Skill]] · [[Notizen/Wissen – Kerzen- und Chartmuster|Wissen – Kerzen- und Chartmuster]] · [[Notizen/Wissen – Kronos (KI-Zukunftsfächer)|Wissen – Kronos (KI-Zukunftsfächer)]] · [[Notizen/Wissen – Optionen|Wissen – Optionen]] · [[Notizen/Wissen – Traden lernen (Lehrbücher)|Wissen – Traden lernen (Lehrbücher)]]
%% BOT-ENDE %%