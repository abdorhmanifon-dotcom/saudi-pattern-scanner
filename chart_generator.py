import mplfinance as mpf
import ta
import matplotlib.pyplot as plt


def create_stock_chart(df, pattern=None):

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

    volume_last = float(df["Volume"].iloc[-1]) / 1000000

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
        panel_ratios=(8, 1, 1),
        volume_panel=1,
        style=style,
        figsize=(16, 8),
        tight_layout=True,
        returnfig=True
    )

    price_ax = axes[0]
    volume_ax = axes[2]
    rsi_ax = axes[4]

    price_ax.set_ylabel("")
    volume_ax.set_ylabel("")
    rsi_ax.set_ylabel("")

    price_ax.margins(x=0)
    volume_ax.margins(x=0)
    rsi_ax.margins(x=0)

    # --------------------------------
    # Fake Breakout
    # --------------------------------

    if (
        pattern
        and pattern.get("detected")
        and "resistance" in pattern
        and "index" in pattern
    ):

        resistance = float(pattern["resistance"])

        price_ax.axhline(
            y=resistance,
            color="#ff9800",
            linestyle="--",
            linewidth=2
        )

        signal_index = int(pattern["index"])

        price_ax.annotate(
            "FAKE BREAKOUT",
            xy=(signal_index, resistance),
            xytext=(signal_index - 12, resistance + 0.7),
            color="#ff9800",
            fontsize=9,
            fontweight="bold",
            arrowprops=dict(
                arrowstyle="->",
                color="#ff9800",
                lw=2
            )
        )

    # --------------------------------
    # Double Bottom
    # --------------------------------

    elif (
        pattern
        and pattern.get("detected")
        and "first_bottom" in pattern
    ):

        first_bottom = int(pattern["first_bottom"])
        second_bottom = int(pattern["second_bottom"])
        neckline = float(pattern["neckline"])

        price_ax.axhline(
            y=neckline,
            color="#2196f3",
            linestyle="--",
            linewidth=2
        )

        price_ax.annotate(
            "BOTTOM 1",
            xy=(
                first_bottom,
                df["Low"].iloc[first_bottom]
            ),
            xytext=(
                first_bottom - 5,
                df["Low"].iloc[first_bottom] - 1
            ),
            fontsize=8,
            color="#2196f3",
            arrowprops=dict(
                arrowstyle="->",
                color="#2196f3"
            )
        )

        price_ax.annotate(
            "BOTTOM 2",
            xy=(
                second_bottom,
                df["Low"].iloc[second_bottom]
            ),
            xytext=(
                second_bottom + 2,
                df["Low"].iloc[second_bottom] - 1
            ),
            fontsize=8,
            color="#2196f3",
            arrowprops=dict(
                arrowstyle="->",
                color="#2196f3"
            )
        )

        price_ax.text(
            second_bottom,
            neckline + 0.4,
            "DOUBLE BOTTOM",
            color="#2196f3",
            fontsize=10,
            fontweight="bold"
        )

    price_ax.set_title(
        f"ALRAJHI (1120)    {last['Close']:.2f} ▲ {change_percent:+.2f}%",
        loc="left",
        fontsize=12,
        fontweight="bold",
        pad=5
    )

    rsi_ax.axhline(
        y=70,
        color="#e53935",
        linewidth=1
    )

    rsi_ax.axhline(
        y=30,
        color="#2e7d32",
        linewidth=1
    )

    rsi_ax.set_ylim(20, 80)

    price_ax.annotate(
        f"{last['Close']:.2f}",
        xy=(1, float(last["Close"])),
        xycoords=("axes fraction", "data"),
        xytext=(6, 0),
        textcoords="offset points",
        color="white",
        fontsize=9,
        fontweight="bold",
        bbox=dict(
            facecolor="#18a118",
            edgecolor="#18a118",
            boxstyle="round,pad=0.2"
        )
    )

    volume_ax.annotate(
        f"{volume_last:.2f}M",
        xy=(1, float(last["Volume"])),
        xycoords=("axes fraction", "data"),
        xytext=(6, 0),
        textcoords="offset points",
        color="white",
        fontsize=8,
        bbox=dict(
            facecolor="#d32f2f",
            edgecolor="#d32f2f",
            boxstyle="round,pad=0.2"
        )
    )

    rsi_ax.annotate(
        f"{current_rsi:.2f}",
        xy=(1, current_rsi),
        xycoords=("axes fraction", "data"),
        xytext=(6, 0),
        textcoords="offset points",
        color="white",
        fontsize=8,
        bbox=dict(
            facecolor="#1388ff",
            edgecolor="#1388ff",
            boxstyle="round,pad=0.2"
        )
    )

    fig.subplots_adjust(
        left=0.01,
        right=0.995,
        top=0.97,
        bottom=0.03,
        hspace=0
    )

    fig.tight_layout(
        pad=0
    )

    plt.savefig(
        "chart.png",
        dpi=300,
        bbox_inches="tight",
        pad_inches=0
    )

    plt.close(fig)

    return "chart.png"
