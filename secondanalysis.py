import time

import pandas as pd
import requests
from pathlib import Path
import numpy as np
prep= pd.read_csv('Data/clean_rates.csv', index_col=0, parse_dates=True)
prep['ret_uzs'] = np.log(prep['USDUZS=X'] / prep['USDUZS=X'].shift(1))
prep['ret_kzt'] = np.log(prep['USDKZT=X'] / prep['USDKZT=X'].shift(1))
jumps = prep[prep['ret_uzs'].abs()>0.02]
print('Candidates for |r|>0.02:', len(jumps))
print(jumps.tail(10))
kzt_anomalies = prep[prep['ret_kzt'].abs()>0.02]
print(len(kzt_anomalies))
print(kzt_anomalies.tail())
prep.to_csv('Data/prep_results.csv')

import requests
out_path = Path('Data/cb_uzs.csv')
dates = prep.index.unique()

if out_path.exists():
    existing = pd.read_csv(out_path, index_col=0, parse_dates=True)
    done_dates = set(existing.index.strftime('%Y-%m-%d'))
    rows = [
        {'Date': idx, 'Rate': val}
       for idx,val in existing.iloc[:,0].items()
    ]
else:
    done_dates = set()
    rows = []
session = requests.Session()
session.headers.update({'User-Agent':'Mozzila/5.0'})
#
def save_uzs():
     if rows:
         df = pd.DataFrame(rows).drop_duplicates(subset='Date').set_index('Date').sort_index()
         df.to_csv("Data/cb_uzs.csv")

for i, dt in enumerate(dates):
     d = pd.to_datetime(dt).strftime('%Y-%m-%d')
     if d in done_dates:
         continue
     url = f"https://cbu.uz/ru/arkhiv-kursov-valyut/json/USD/{d}/"

     for attempt in range(3):

         try:
             resp = session.get(url, timeout=5)
             resp.raise_for_status()
             data = resp.json()
             if data:
                 rows.append({'Date': pd.to_datetime(d), 'Rate': float(data[0]['Rate'])})
                 break
         except Exception as ex:
             if attempt == 2:
                 print(f"Error at {d}: {ex}")
             else:
                 time.sleep(2*(attempt+1))

if i % 100 == 0:
     save_uzs()
     print(f'UZS {i}/{len(dates)} | rows= {len(rows)}', flush=True)
     time.sleep(0.5)
save_uzs()







import xml.etree.ElementTree as ET

kzt_path = Path('Data/cb_kzt.csv')
if kzt_path.exists() and kzt_path.stat().st_size>0:
    existing2 = pd.read_csv(kzt_path, index_col=0, parse_dates=True)
    done_dates2=set(existing2.index.strftime('%d.%m.%Y'))
    rows_kzt = [
        {'Date': pd.to_datetime(idxs), 'Rate': vall}
        for idxs,vall in existing2.iloc[:,0].items()
    ]
else:
    done_dates2 = set()
    rows_kzt= []
def save_kzt():
    if rows_kzt:
        cb_kzt = pd.DataFrame(rows_kzt).drop_duplicates(subset='Date').set_index('Date').sort_index()
        cb_kzt.to_csv('Data/cb_kzt.csv')


dates_kzt = prep.index.unique()
for i, dt2 in enumerate(dates_kzt):
    d2 = pd.to_datetime(dt2).strftime('%d.%m.%Y')
    if d2 in done_dates2:
        continue

    url_kzt = f'https://nationalbank.kz/rss/get_rates.cfm?fdate={d2}'


    for attempt2 in range(3):
        try:
            resp2 = session.get(url_kzt, timeout=5)
            resp2.raise_for_status()
            root = ET.fromstring(resp2.text)
            found = False
            for item in root.findall('item'):
                title_el = item.find('title')
                if title_el is not None and (title_el.text or '').strip() == 'USD':
                 desc_el = item.find('description')
                 quant_el = item.find('quant')
                 if desc_el is not None and quant_el is not None:

                    rate = float(desc_el.text) / float(quant_el.text)
                    rows_kzt.append({'Date': pd.to_datetime(dt2), 'Rate': rate})
                    found = True
                    break
            if found:
                break
        except Exception as ex:
            if attempt2 == 2:
                print(f'Error at {d2}: {ex}')
        else:
            time.sleep(2 * (attempt2 + 1))

if i % 100 == 0:
    save_kzt()
    print(f'KZT {i}/{len(dates_kzt)} | rows= {len(rows_kzt)}', flush=True)
time.sleep(0.5)
save_kzt()










