import yfinance as yf


def get_stock_data(symbol):

    stock = yf.Ticker(symbol)

    df = stock.history(
        period="6mo",
        interval="1d"
    )

    df = df.dropna()

    return df
