def detect_fake_breakout(df):

    high_20 = df["High"].rolling(20).max()

    resistance = high_20.iloc[-2]

    yesterday_close = df["Close"].iloc[-2]

    today_close = df["Close"].iloc[-1]

    today_high = df["High"].iloc[-1]

    breakout = today_high > resistance

    failed_breakout = today_close < resistance

    if breakout and failed_breakout:

        return {
            "detected": True,
            "resistance": resistance,
            "price": today_close,
            "confidence": 80
        }

    return {
        "detected": False
    }
