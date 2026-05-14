import pandas as pd

path = "/Users/macbookair/Downloads/indices/DE30_EUR_1m_4y.csv"

def load_dataframe_csv(path):

    dataframe = pd.read_csv(path, parse_dates=['timestamp'])
    dataframe = dataframe.set_index('timestamp')
    dataframe = dataframe.sort_index()

    if dataframe.empty:
        raise ValueError("DataFrame jest pusty")
    
    required_columns = {'open','high','low','close','volume'}
    missing = required_columns - set(dataframe.columns)

    if missing:
        raise ValueError(f"Brakuje {missing} kolumn")

    return dataframe

def resample_ohlcv(df, interval):

    df_interval = df.resample(interval).agg({
        'open': 'first',
        'high': 'max',
        'low': 'min',
        'close': 'last',
        'volume': 'sum'
    })

    df_interval = df_interval.dropna()

    return df_interval

if __name__ == "__main__":
    path = "/Users/macbookair/Downloads/indices/DE30_EUR_1m_4y.csv"
    data = load_dataframe_csv(path)
    print(data.head())
    print(f"Total rows: {len(data)}")
    data_daily = resample_ohlcv(data, '1D')
    print(data_daily.tail())