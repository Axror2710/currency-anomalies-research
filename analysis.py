import numpy as np
import yfinance as yf
import pandas as pd
tickers = ['USDKZT=X','USDUZS=X']
raw = yf.download(tickers, start='2021-01-01', auto_adjust= False)['Close']
print(raw.tail())
print(f'\nКоличество строк:{len(raw)}"')
print((f'Общее колво пропущенных: {raw.isna().sum()}'))
valuess = raw
if valuess.empty:
    raise ValueError("Таблица валюты пустая")
missing = valuess.isna().sum()
if missing.sum()>0:
    print("Найдены пропуски в ценах")
    valuess=valuess.dropna()

print(f'\nКоличество строк:{len(raw)}"')
valuess.to_csv("Data/clean_rates.csv")

prep = pd.read_csv("Data/clean_rates.csv", index_col=0,parse_dates=True)

returns= prep.pct_change().dropna()
mean_returns= returns.mean()
cov_returns= returns.cov()
print(returns)
print(f'Mean day: {mean_returns}')
print(f"Cov day: {cov_returns}")
volatility = returns.std()
print(f'Volatility per day:\n{volatility}')

print(returns.corr())
print(returns.min())
print(returns.max())
volatility_year = returns.std() *np.sqrt(252)
mean_returns_year = mean_returns *252
cov_returns_year = cov_returns *252
print(f'Mean year:\n{mean_returns_year}')
print(f'Cov year:\n{cov_returns_year}')
print(f'Yearly volatility:\n {volatility_year} ')

anomalies = returns['USDUZS=X'].abs()>0.02
true_anomalies = returns[anomalies]


anom_df = pd.read_csv('Data/results.csv', index_col='Date')
print(prep.loc[anom_df.index].head(15))
clean_returns = returns.drop(index=true_anomalies.index)
print('Clean yearly mean return:\n', clean_returns.mean() * 252)
print('\nClean yearly covalent return:\n', clean_returns.cov()*252)
print('\nClean yearly volatility:\n', clean_returns.std()*(252**0.5))
print('\nClean correlation:\n',clean_returns.corr())

import matplotlib.pyplot as plt

plt.figure(figsize=(12,6))
plt.plot(raw.index,raw['USDUZS=X'], label='USD/UZS (raw Yahoo Finance)', color='#1f77b4', linewidth=1.2, alpha=0.8)
anomalies_prices = raw.loc[true_anomalies.index,"USDUZS=X"]
plt.scatter(anomalies_prices.index,anomalies_prices,color='red', label='Detected anomalies(42 days)', s=25,zorder=5)
plt.title("USD/UZS exchange rate: Raw data & Detected Feed Anomalies",fontsize=14, fontweight='bold')
plt.xlabel('Date',fontsize=11)
plt.ylabel("Exchange rate (UZS per 1 USD)",fontsize=11)
plt.grid(True,linestyle='--',alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig('usd_uzs_anomalies.png',dpi=300)
plt.show()
