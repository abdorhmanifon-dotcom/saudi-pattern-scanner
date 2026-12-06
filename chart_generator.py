import pandas as pd
import mplfinance as mpf


def create_test_chart():

    data = {
        "Open":  [100,102,101,103,105,104,103,102,101,102],
        "High":  [103,104,103,106,107,105,104,103,103,104],
        "Low":   [99,100,100,102,103,102,101,100,99,100],
        "Close": [102,101,103,105,104,103,102,101,102,103],
    }

    df = pd.DataFrame(data)

    df.index = pd.date_range(
        start="2025-01-01",
        periods=len(df),
        freq="D"
    )

    mpf.plot(
        df,
        type="candle",
        style="yahoo",
        volume=False,
        savefig="chart.png"
    )

    return "chart.png"
