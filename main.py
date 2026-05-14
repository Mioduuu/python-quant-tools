from loader import load_dataframe_csv, resample_ohlcv
from sma import add_sma, add_signal, generate_trades, add_shifted_signal
from trades_analyzer import print_report

def main():
    path = "/Users/macbookair/Downloads/indices/DE30_EUR_1m_4y.csv"

    df = load_dataframe_csv(path)
    df_daily = resample_ohlcv(df, "1D")

    df_daily = add_sma(df_daily, 20, 50)
    df_daily = add_signal(df_daily)
    df_daily = add_shifted_signal(df_daily)

    trades = generate_trades(df_daily, "DE30_EUR")

    print_report(trades)

if __name__ == "__main__":
    main()