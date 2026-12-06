import mplfinance as mpf
import ta


def create_stock_chart(df):

    df = df.tail(180).copy()

    # RSI
    rsi = ta.momentum.RSIIndicator(
        close=df["Close"],
        window=14
    )

    df["RSI"] = rsi.rsi()

    last = df.iloc[-1]
    prev = df.iloc[-2]

    current_rsi = float(df["RSI"].iloc[-1])

    change_percent = (
        (last["Close"] - prev["Close"])
        / prev["Close"]
    ) * 100

    volume_last = float(df["Volume"].iloc[-1]) / 1_000_000

    # RSI Plot
    rsi_plot = mpf.make_addplot(
        df["RSI"],
        panel=2,
        color="#1388ff",
        width=1.5
    )

    # Candles
    mc = mpf.make_marketcolors(
        up="#18a118",
        down="#000000",
        edge="inherit",
        wick="inherit",
        volume="inherit"
    )

    style = mpf.make_mpf_style(
        marketcolors=mc,
        facecolor="#f4f0e8",
        figcolor="#f4f0e8",
        gridstyle="",
        y_on_right=True
    )

    fig, axes = mpf.plot(
        df,
        type="candle",
        volume=True,
        addplot=[rsi_plot],
        panel_ratios=(6, 1.8, 1.8),
        volume_panel=1,
        style=style,
        figsize=(14, 8),
        returnfig=True
    )

    price_ax = axes[0]
    volume_ax = axes[2]
    rsi_ax = axes[4]

    # معلومات السعر بالأعلى
    title = (
        f"الراجحي (1120)    يومي    "
        f"{last['Close']:.2f}   "
        f"{change_percent:+.2f}%\n"
        f"O:{last['Open']:.2f}   "
        f"H:{last['High']:.2f}   "
        f"L:{last['Low']:.2f}   "
        f"C:{last['Close']:.2f}"
    )

    price_ax.set_title(
        title,
        loc="left",
        fontsize=9,
        pad=6
    )

    # معلومات الحجم
    volume_ax.text(
        0.01,
        0.90,
        f"VOL {volume_last:.2f}M",
        transform=volume_ax.transAxes,
        fontsize=9,
        color="green"
    )

    # خطوط RSI
    rsi_ax.axhline(
        y=70,
        color="red",
        linewidth=1
    )

    rsi_ax.axhline(
        y=30,
        color="green",
        linewidth=1
    )

    # نص RSI
    rsi_ax.text(
        0.01,
        0.90,
        f"RSI(14) RSI:{current_rsi:.2f}",
        transform=rsi_ax.transAxes,
        fontsize=9,
        color="#1388ff"
    )

    # قيمة RSI الحالية
    rsi_ax.text(
        0.96,
        0.90,
        f"{current_rsi:.2f}",
        transform=rsi_ax.transAxes,
        fontsize=9,
        color="#1388ff",
        ha="right",
        bbox=dict(
            facecolor="white",
            edgecolor="#1388ff",
            pad=2
        )
    )

    rsi_ax.set_ylim(20, 80)

    fig.savefig(
        "chart.png",
        dpi=300,
        bbox_inches="tight"
    )

    return "chart.png"
