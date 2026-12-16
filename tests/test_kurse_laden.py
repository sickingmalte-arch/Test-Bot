"""Kurse laden: Der Bot fragt Yahoo mit Startdatum (fester Zeitraum) statt mit period="5y" („range=5y“). Am
16.12.2026 lieferte die „range“-Abfrage die Kerze vom Vortag noch um 13:33 Uhr nicht, die mit Startdatum schon
um 11:13 Uhr."""
import pathlib
import sys

import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import hilfe  # noqa: E402

sw = hilfe.bot()


def test_kurse_mit_startdatum_statt_range(monkeypatch):
    aufrufe = []

    def download(tickers, **kw):
        aufrufe.append((list(tickers), kw))
        tage = pd.bdate_range("2026-12-10", "2026-12-15")
        spalten = pd.MultiIndex.from_product([list(tickers), ["Open", "High", "Low", "Close", "Volume"]])
        return pd.DataFrame(100.0, index=tage, columns=spalten)

    monkeypatch.setattr(sw.yf, "download", download)
    daten, gruende = sw.lade_kurse(["AAPL", "MSFT"], sw.YahooMeldungen())

    assert set(daten) == {"AAPL", "MSFT"} and not gruende
    assert daten["AAPL"].index[-1] == pd.Timestamp("2026-12-15")
    assert len(aufrufe) == 1  # alles in einem Rutsch, kein zweiter Versuch nötig
    _, kw = aufrufe[0]
    assert "period" not in kw
    vor_5_jahren = pd.Timestamp.now(tz=sw.NY).tz_localize(None).normalize() - pd.DateOffset(years=5)
    assert abs((pd.Timestamp(kw["start"]) - vor_5_jahren).days) <= 1
    assert kw["interval"] == "1d" and kw["auto_adjust"] is True
