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

    current_rsi = float(df["RSI"].iloc[-1])

    change_percent = (
        (last["Close"] - prev["Close"])
        / prev["Close"]
    ) * 100

    volume_last = float(df["Volume"].iloc[-1]) / 1_000_000

    rsi_plot = mpf.make_addplot(
        df["RSI"],
        panel=2,
        color="#1388ff",
        width=1.5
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
        panel_ratios=(7.5, 1.2, 1.2),
        volume_panel=1,
        style=style,
        figsize=(14, 7),
        returnfig=True
    )

    price_ax = axes[0]
    volume_ax = axes[2]
    rsi_ax = axes[4]

    title = (
        f"الراجحي (1120)\n"
        f"{last['Close']:.2f} ▲ {change_percent:+.2f}%"
    )

    price_ax.set_title(
        title,
        loc="left",
        fontsize=11,
        pad=6
    )

    # RSI Levels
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

    rsi_ax.set_ylim(20, 80)

    # Current Price Label
    price_ax.annotate(
        f"{last['Close']:.2f}",
        xy=(1, float(last["Close"])),
        xycoords=("axes fraction", "data"),
        xytext=(8, 0),
        textcoords="offset points",
        bbox=dict(
            fc="#18a118",
            ec="#18a118",
            pad=2
        ),
        color="white",
        fontsize=8
    )

    # Volume Label
    volume_ax.annotate(
        f"{volume_last:.2f}M",
        xy=(1, float(last["Volume"])),
        xycoords=("axes fraction", "data"),
        xytext=(8, 0),
        textcoords="offset points",
        bbox=dict(
            fc="#d32f2f",
            ec="#d32f2f",
            pad=2
        ),
        color="white",
        fontsize=8
    )

    # RSI Label
    rsi_ax.annotate(
        f"{current_rsi:.2f}",
        xy=(1, current_rsi),
        xycoords=("axes fraction", "data"),
        xytext=(8, 0),
        textcoords="offset points",
        bbox=dict(
            fc="#1388ff",
            ec="#1388ff",
            pad=2
        ),
        color="white",
        fontsize=8
    )

    # ضبط الهوامش
    fig.subplots_adjust(
        top=0.93,
        left=0.04,
        right=0.96,
        bottom=0.06,
        hspace=0
    )

    fig.savefig(
        "chart.png",
        dpi=300,
        bbox_inches="tight"
    )

    return "chart.png"
