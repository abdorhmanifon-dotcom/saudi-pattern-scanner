def detect_double_bottom(df):

    lows = df["Low"]

    best_pattern = None

    for i in range(20, len(df) - 30):

        low1 = lows.iloc[i]

        for j in range(i + 15, min(i + 60, len(df))):

            low2 = lows.iloc[j]

            diff = abs(low1 - low2) / low1

            if diff > 0.025:
                continue

            neckline = df["High"].iloc[i:j].max()

            bounce = (
                neckline - min(low1, low2)
            ) / min(low1, low2)

            if bounce < 0.06:
                continue

            confirmed = (
                df["Close"].iloc[-1]
                > neckline
            )

            best_pattern = {
                "detected": True,
                "confirmed": confirmed,
                "first_bottom": i,
                "second_bottom": j,
                "neckline": neckline,
                "confidence": min(
                    95,
                    int(70 + bounce * 200)
                )
            }

    if best_pattern:
        return best_pattern

    return {
        "detected": False
    }
