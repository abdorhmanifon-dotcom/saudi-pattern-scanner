def fake_breakout_overlay(price_ax, pattern):

    resistance = pattern["resistance"]

    price_ax.axhline(
        y=resistance,
        color="orange",
        linewidth=2,
        linestyle="--"
    )

    price_ax.text(
        0.02,
        resistance,
        "FAKE BREAKOUT",
        color="orange",
        fontsize=10,
        fontweight="bold",
        transform=price_ax.get_yaxis_transform()
    )
