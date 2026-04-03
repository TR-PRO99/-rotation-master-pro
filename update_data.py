import yfinance as yf
import pandas as pd
import json

tickers_dict = {
    "Technologie": "XLK", "Énergie": "XLE", "Financier": "XLF",
    "Soins de santé": "XLV", "Industriels": "XLI", "Matériaux de base": "XLB",
    "Consommation cyclique": "XLY", "Défense du consommateur": "XLP",
    "Services publics": "XLU", "Services de communication": "XLC", 
    "Immobilier": "XLRE", "Crypto (BTC)": "BTC-USD",
    "S&P 500": "^GSPC", "NASDAQ": "^IXIC", "Dow Jones": "^DJI",
    "DAX 40": "^GDAXI", "Nikkei 225": "^N225", "Hang Seng": "^HSI",
    "Dollar Index": "DX-Y.NYB", "EUR/USD": "EURUSD=X", "OR": "GC=F"
}

# Téléchargement
data = yf.download(list(tickers_dict.values()), start="2020-01-01", auto_adjust=True)['Close']
perf_1d = data.pct_change(1)
perf_1w = data.pct_change(5)
perf_1m = data.pct_change(21)

data_final = {}
for date in data.index:
    date_str = date.strftime('%Y-%m-%d')
    day_results = []
    for name, ticker in tickers_dict.items():
        try:
            d1 = perf_1d.loc[date, ticker]
            if pd.notna(d1):
                day_results.append({
                    "s": name,
                    "d1": round(float(d1) * 100, 2),
                    "w1": round(float(perf_1w.loc[date, ticker]) * 100, 2),
                    "m1": round(float(perf_1m.loc[date, ticker]) * 100, 2)
                })
        except: continue
    if day_results: data_final[date_str] = day_results

# Écriture du fichier pour le site
with open('sector_data.js', 'w') as f:
    f.write("const sectorHistory = " + json.dumps(data_final) + ";")
