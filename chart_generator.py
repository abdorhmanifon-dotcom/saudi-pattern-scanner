import mplfinance as mpf
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


def create_stock_chart(df):

    market_colors = mpf.make_marketcolors(
        up="#00C853",
        down="#E53935",
        wick="inherit",
        edge="inherit",
        volume="inherit"
    )

    style = mpf.make_mpf_style(
        base_mpf_style="yahoo",
        marketcolors=market_colors,
        gridstyle=":",
        facecolor="#ffffff"
    )

    fig, axlist = mpf.plot(
        df.tail(120),
        type="candle",
        volume=True,
        style=style,
        figsize=(14, 8),
        returnfig=True
    )

    price_ax = axlist[0]

    last_close = float(df["Close"].iloc[-1])

    price_ax.axhline(
        y=last_close,
        color="#1976D2",
        linestyle="--",
        linewidth=1.5
    )

    price_ax.text(
        len(df.tail(120)) - 10,
        last_close,
        f"Close {last_close:.2f}",
        color="#1976D2",
        fontsize=10,
        bbox=dict(
            facecolor="white",
            edgecolor="#1976D2"
        )
    )

    price_ax.set_title(
        "AL RAJHI (1120) - Daily",
        fontsize=16,
        fontweight="bold"
    )

    # هدف
    price_ax.axhline(
        y=64,
        color="green",
        linewidth=2
    )

    price_ax.text(
        len(df.tail(120)) - 15,
        64,
        "Target",
        color="green"
    )

    # وقف خسارة
    price_ax.axhline(
        y=60,
        color="red",
        linewidth=2
    )

    price_ax.text(
        len(df.tail(120)) - 15,
        60,
        "Stop Loss",
        color="red"
    )

    # مستطيل تجريبي مثل الشارت المرجعي
    box = Rectangle(
        (25, 58),
        25,
        10,
        linewidth=2,
        edgecolor="blue",
        facecolor="khaki",
        alpha=0.3
    )

    price_ax.add_patch(box)

    price_ax.text(
        28,
        65,
        "Wave 1",
        fontsize=10,
        color="black"
    )

    plt.savefig(
        "chart.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    return "chart.png"
