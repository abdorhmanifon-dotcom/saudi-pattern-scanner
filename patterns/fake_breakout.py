def detect_fake_breakout(df):

    resistance = df["High"].rolling(20).max().iloc[-2]

    last_high = df["High"].iloc[-1]
    last_close = df["Close"].iloc[-1]

    breakout = last_high > resistance
    failed = last_close < resistance

    if breakout and failed:

        return {
            "detected": True,
            "resistance": resistance,
            "price": last_close,
            "confidence": 85
        }

    return {
        "detected": False
    }
