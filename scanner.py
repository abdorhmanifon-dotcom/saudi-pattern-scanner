from stock_data import get_stock_data

from patterns.fake_breakout import detect_fake_breakout
from patterns.double_bottom import detect_double_bottom

from market_symbols import SAUDI_STOCKS


def scan_market():

    results = []

    for symbol in SAUDI_STOCKS:

        try:

            print(f"Scanning {symbol}")

            df = get_stock_data(symbol)

            double_bottom = detect_double_bottom(df)

            if double_bottom["detected"]:

                results.append({
                    "symbol": symbol,
                    "pattern": "DOUBLE_BOTTOM",
                    "confidence": double_bottom["confidence"],
                    "data": double_bottom
                })

                continue

            fake_breakout = detect_fake_breakout(df)

            if fake_breakout["detected"]:

                results.append({
                    "symbol": symbol,
                    "pattern": "FAKE_BREAKOUT",
                    "confidence": fake_breakout["confidence"],
                    "data": fake_breakout
                })

        except Exception as e:

            print(symbol, str(e))

    results.sort(
        key=lambda x: x["confidence"],
        reverse=True
    )

    return results[:5]
