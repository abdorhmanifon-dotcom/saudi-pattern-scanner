def detect_double_bottom(df):

    lows = df["Low"]

    for i in range(20, len(df) - 20):

        low1 = lows.iloc[i]

        for j in range(i + 10, min(i + 40, len(df))):

            low2 = lows.iloc[j]

            diff = abs(low1 - low2) / low1

            if diff < 0.03:

                neckline = df["High"].iloc[i:j].max()

                return {
                    "detected": True,
                    "first_bottom": i,
                    "second_bottom": j,
                    "neckline": neckline,
                    "confidence": 80
                }

    return {
        "detected": False
    }
