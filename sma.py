from loader import load_dataframe_csv, resample_ohlcv
import pandas as pd

def add_sma(data, fast_window, slow_window):
    data["sma_fast"] = data["close"].rolling(window=fast_window).mean()
    data["sma_slow"] = data["close"].rolling(window=slow_window).mean()

    return data

# Old function, replaced with vectorization
# def add_signal(data):
#     signals = []
#     for index, row in data.iterrows():
#         if pd.isna(row["sma_fast"]) or pd.isna(row["sma_slow"]):
#             signals.append(0)
#         elif row["sma_fast"] > row["sma_slow"]:
#             signals.append(1)
#         else:
#             signals.append(-1)
#     data["signal"] = signals
#     return data

def add_signal(data):
    data["signal"] = 0
    data.loc[data["sma_fast"] > data["sma_slow"], "signal"] = 1
    data.loc[data["sma_fast"] < data["sma_slow"], "signal"] = -1
    return data

def add_shifted_signal(data):
    data["shifted_signal"] = data["signal"].shift(1)
    return data

def generate_trades(data, pair):
    position = None
    trades= []

    for date, row in data.iterrows():
        signal = row["shifted_signal"]
        price = row["open"]

        if pd.isna(signal):
            continue

        if position is None:
            if signal == 1 or signal == -1:
                position = {
                    'direction': signal,
                    'entry_date': date,
                    'entry_price': price,
                }
        else:
            if signal != position["direction"]:
                delta = date - position["entry_date"]
                duration_min = delta.total_seconds() / 60

                pnl = (price - position["entry_price"]) * position["direction"]
                
                trades.append({
                    "pair": pair,
                    "direction": position["direction"],
                    "entry_date": position["entry_date"],
                    "entry_price": position["entry_price"],
                    "exit_date": date,
                    "exit_price": price,
                    "duration_min": duration_min,
                    "pnl": pnl,
                })


                position = None

    return trades

if __name__ == "__main__":
    path = "/Users/macbookair/Downloads/indices/DE30_EUR_1m_4y.csv"

    df = load_dataframe_csv(path)
    df_daily = resample_ohlcv(df, "D")

    df_daily_sma = add_sma(df_daily,20,50)
    df_daily_sma_signal = add_signal(df_daily_sma)
    df_daily_sma_signal_shift = add_shifted_signal(df_daily_sma_signal)

    trades = generate_trades(df_daily_sma_signal_shift, "DE30_EUR")
    print(trades[0])
    print(trades[1])
    print(len(trades))