import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
cb_kzt = pd.read_csv('Data/cb_kzt.csv',index_col=0,parse_dates=True)
cb_uzs = pd.read_csv('Data/cb_uzs.csv',index_col=0,parse_dates=True)
clean_rates= pd.read_csv('Data/clean_rates.csv',index_col=0,parse_dates=True)
prep_results = pd.read_csv('Data/prep_results.csv',index_col=0,parse_dates=True)

cb_kzt_idx = pd.to_datetime(cb_kzt.index).normalize()
prep_idx = pd.to_datetime(prep_results.index).normalize()
missing = prep_idx.difference(cb_kzt_idx)

print(f'missing count: {len(missing)}')
print(missing.to_series().diff().dt.days.value_counts().head())
compare = pd.DataFrame({'yf_uzs': prep_results['USDUZS=X'], 'yf_kzt': prep_results['USDKZT=X'],'cb_uzs': cb_uzs['Rate'], 'cb_kzt': cb_kzt['Rate']})
log_values = pd.DataFrame({'yf_uzs_log': prep_results['ret_uzs'], 'yf_kzt_log':prep_results['ret_kzt']})

log_values['cb_uzs_log'] = np.log(compare['cb_uzs']/compare['cb_uzs'].shift(1))
log_values['cb_kzt_log'] = np.log(compare['cb_kzt']/compare['cb_kzt'].shift(1))

anomalies = pd.DataFrame({'yf_uzs': log_values['yf_uzs_log'].abs()>0.02,
                          'yf_kzt': log_values['yf_kzt_log'].abs()>0.02,
                          'cb_uzs': log_values['cb_uzs_log'].abs()>0.02,
                          'cb_kzt':log_values['cb_kzt_log'].abs()>0.02

                          })
print(anomalies.sum())
print(anomalies[anomalies['cb_uzs']])
print(log_values.loc['2022-03-16':'2022-03-22'])
print(log_values.loc['2023-08-09':'2023-08-15'])
print(log_values[anomalies['yf_uzs']][['yf_uzs_log', 'cb_uzs_log']])

print(anomalies.sum())
print(log_values[anomalies['yf_kzt']][['yf_kzt_log', 'cb_kzt_log']])


fake_uzs = log_values[anomalies['yf_uzs']].drop('2023-08-14',errors='ingore')
print(len(fake_uzs))
log_values.drop(index=fake_uzs.index)
print(log_values.head(5))
print('Correlation:')
print(log_values[['yf_uzs_log','yf_kzt_log', 'cb_uzs_log','cb_kzt_log']].corr().round(5))

print('\nVolatility (daily):')
print(log_values.std().round(5))

for lag in (-2,-1,0,1,2):
    shifted = log_values['cb_uzs_log'].shift(lag)
    corr_lag = shifted.corr(log_values['cb_kzt_log'])
    print(f'lag {lag:+d}: {corr_lag:.4f}')

clean_log  = log_values.drop(index=fake_uzs.index, errors='ignore')
print('Log values (raw):')
print(log_values[['yf_uzs_log','yf_kzt_log', 'cb_uzs_log','cb_kzt_log']].corr().round(5))

print('Clean log values (without fake_uzs):')
print(clean_log[['yf_uzs_log','yf_kzt_log', 'cb_uzs_log','cb_kzt_log']].corr().round(5))

import matplotlib.pyplot as mlt
cols = ['yf_uzs_log','yf_kzt_log', 'cb_uzs_log','cb_kzt_log']
raw_corr = log_values[cols].corr()
clean_corr = clean_log[cols].corr()
fig,axes = plt.subplots(1,2, figsize=(14,6))
for ax, mat, title in zip(
    axes,
    [raw_corr,clean_corr],
    ['Daily corr: raw(USD/KZT)','Daily corr: clean (UZS / KZT)']



):
    im = ax.imshow(mat.values, vmin=-1,vmax=1,cmap='coolwarm')
    ax.set_title(title)
    ax.set_xticks(range(len(cols)))
    ax.set_yticks(range(len(cols)))
    ax.set_xticklabels(cols, rotation=25, ha='right')
    ax.set_yticklabels(cols)
    for i in range(len(cols)):
        for j in range(len(cols)):
            val = mat.values[i,j]
            ax.text(j,i, f"{val:.2f}",ha='center',va='center',color='black', fontsize=9)
fig.subplots_adjust(right=0.88,wspace=0.30)

cbar_ax = fig.add_axes([0.90,0.15,0.025,0.70])
fig.colorbar(im,cax=cbar_ax)
plt.savefig('daily_corr_comparison.png', dpi=200, bbox_inches='tight')
plt.show()




