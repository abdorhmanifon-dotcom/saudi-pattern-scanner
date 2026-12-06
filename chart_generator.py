import mplfinance as mpf
import pandas as pd
import ta


def create_stock_chart(df):

    df = df.tail(180).copy()

    rsi = ta.momentum.RSIIndicator(
        close=df["Close"],
        window=14
    )

    df["RSI"] = rsi.rsi()

    rsi_plot = mpf.make_addplot(
        df["RSI"],
        panel=2,
        color="dodgerblue",
        width=1.2
    )

    mc = mpf.make_marketcolors(
        up="#18a118",
        down="#000000",
        edge="inherit",
        wick="inherit",
        volume="inherit"
    )

    style = mpf.make_mpf_style(
        marketcolors=mc,
        facecolor="#f6f3ec",
        edgecolor="#000000",
        figcolor="#f6f3ec",
        gridstyle="",
        y_on_right=True
    )

    mpf.plot(
        df,
        type="candle",
        style=style,
        volume=True,
        addplot=[rsi_plot],
        panel_ratios=(6, 1.5, 1.5),
        figsize=(14, 8),
        volume_panel=1,
        title="",
        ylabel="",
        ylabel_lower="",
        savefig=dict(
            fname="chart.png",
            dpi=300,
            bbox_inches="tight"
        )
    )

    return "chart.png"
