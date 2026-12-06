import mplfinance as mpf


def create_stock_chart(df):

    output_file = "chart.png"

    mpf.plot(
        df,
        type="candle",
        style="yahoo",
        volume=True,
        figsize=(14, 8),
        title="AL RAJHI - 1120",
        savefig=output_file
    )

    return output_file
