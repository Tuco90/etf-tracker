import yfinance as yf
import pandas as pd

with open('tickers.txt', 'r') as f:
    tickers = [line.strip() for line in f if line.strip()]

all_data = {}

for ticker in tickers:
    # Scarica dati 2024
    df = yf.download(ticker, start="2024-01-01", end="2024-12-31")
    # Estrai solo la chiusura (Close)
    all_data[ticker] = df['Close']

# Combina tutto in un unico file CSV
final_df = pd.DataFrame(all_data)
final_df.to_csv('dati_2024.csv')
