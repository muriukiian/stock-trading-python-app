import requests
import os
import csv
from dotenv import load_dotenv
load_dotenv()

massive_api_key = os.getenv("MASSIVE_API_KEY")
limit =1000
url = f'https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit={limit}&sort=ticker&apiKey={massive_api_key}'

response = requests.get(url)
tickers = []

data = response.json()

for ticker in data['results']:
    tickers.append(ticker)

#while 'next_url' in data:
 #   print('requesting next page', data['next_url'])
  ## data = response.json()
    #print(data)
    #for ticker in data['results']:
     #   tickers.append(ticker)

print(len(tickers))
example_ticker = {
    'ticker': 'HEWJ',
    'name': 'iShares Currency Hedged MSCI Japan ETF',
    'market': 'stocks',
    'locale': 'us',
    'primary_exchange': 'ARCX',
    'type': 'ETF',
    'active': True,
    'currency_name': 'usd',
    'cik': '0001100663',
    'composite_figi': 'BBG005XKRJK4',
    'share_class_figi': 'BBG005XKRJL3',
    'last_updated_utc': '2026-01-18T07:05:18.164036684Z'
}

fieldnames = list(example_ticker.keys())
output_csv = 'ticker.csv'
with open(output_csv, mode='w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for t in tickers:
        row = {key: t.get(key, '') for key in fieldnames}
        writer.writerow(row)

print(f'Wrote {len(tickers)} rows to {output_csv}')