import mplfinance as mpf
import ta


def create_stock_chart(df):

    df = df.tail(180).copy()

    rsi = ta.momentum.RSIIndicator(
        close=df["Close"],
        window=14
    )

    df["RSI"] = rsi.rsi()

    last = df.iloc[-1]
    prev = df.iloc[-2]

    change_percent = (
        (last["Close"] - prev["Close"])
        / prev["Close"]
    ) * 100

    rsi_plot = mpf.make_addplot(
        df["RSI"],
        panel=2,
        color="#1E88E5",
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

    fig, axes = mpf.plot(
        df,
        type="candle",
        style=style,
        volume=True,
        addplot=[rsi_plot],
        panel_ratios=(6, 1.5, 1.5),
        figsize=(14, 8),
        volume_panel=1,
        returnfig=True
    )

    price_ax = axes[0]
    rsi_ax = axes[4]

    # معلومات أعلى الشارت
    title = (
        f"ALRAJHI (1120)    "
        f"O:{last['Open']:.2f}  "
        f"H:{last['High']:.2f}  "
        f"L:{last['Low']:.2f}  "
        f"C:{last['Close']:.2f}    "
        f"{change_percent:+.2f}%"
    )

    price_ax.set_title(
        title,
        fontsize=10,
        loc="left",
        pad=10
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

    # قيمة RSI الحالية
    current_rsi = float(df["RSI"].iloc[-1])

    rsi_ax.text(
        len(df) - 5,
        current_rsi,
        f"{current_rsi:.2f}",
        color="#1E88E5",
        fontsize=9,
        bbox=dict(
            facecolor="white",
            edgecolor="#1E88E5"
        )
    )

    rsi_ax.set_ylim(20, 80)

    fig.savefig(
        "chart.png",
        dpi=300,
        bbox_inches="tight"
    )

    return "chart.png"
