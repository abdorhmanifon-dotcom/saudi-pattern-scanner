def detect_fake_breakout(df):

    for i in range(20, len(df)):

        resistance = df["High"].iloc[i-20:i].max()

        high = df["High"].iloc[i]

        close = df["Close"].iloc[i]

        if high > resistance and close < resistance:

            return {
                "detected": True,
                "index": i,
                "resistance": resistance,
                "price": close,
                "confidence": 85
            }

    return {
        "detected": False
    }
