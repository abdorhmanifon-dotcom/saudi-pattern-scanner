import mplfinance as mpf
import ta
import matplotlib.pyplot as plt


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

    # إزالة العناوين الجانبية
    price_ax.set_ylabel("")
    volume_ax.set_ylabel("")
    rsi_ax.set_ylabel("")

    # إزالة الهوامش الداخلية
    price_ax.margins(x=0)
    volume_ax.margins(x=0)
    rsi_ax.margins(x=0)

    # عنوان علوي
    price_ax.set_title(
        f"الراجحي (1120)    {last['Close']:.2f} ▲ {change_percent:+.2f}%",
        loc="left",
        fontsize=12,
        fontweight="bold",
        pad=5
    )

    # RSI
    rsi_ax.axhline(
