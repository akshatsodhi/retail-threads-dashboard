import pandas as pd
import numpy as np

def clean(raw):
    d = raw.copy(); log = []
    def record(action, count): log.append({'Action':action,'Affected rows':int(count)})
    d.columns = d.columns.str.lower(); record('Standardise column names',len(d))
    for c in d.select_dtypes('object'):
        v=d[c].str.strip().str.replace('’',"'",regex=False); record('Standardise '+c,(v!=d[c]).sum()); d[c]=v.astype('category')
    for c in ['quantity_sold','customer_age','stock_availability']: d[c]=d[c].astype('Int64')
    for c in list(d.columns):
        if d[c].isna().any(): d[c+'_missing']=d[c].isna(); record('Missing '+c,d[c].isna().sum())
    for c,flag in [('selling_price','price_invalid'),('cost_price','cost_invalid'),('purchase_frequency','frequency_invalid')]:
        d[flag]=d[c].le(0); d[c+'_clean']=d[c].mask(d[flag]); record('Invalid '+c,d[flag].sum())
    p,c=d.selling_price_clean,d.cost_price_clean
    d['unit_margin']=p-c; d['margin_pct']=100*(p-c)/p; d['is_below_cost']=(p<c).where(p.notna()&c.notna())
    d['net_unit_price']=p*(1-d.discount_percentage/100); d['computed_revenue']=d.net_unit_price*d.quantity_sold
    d['age_group']=pd.cut(d.customer_age,[17,24,34,44,54,64],labels=['18–24','25–34','35–44','45–54','55–64'])
    d['price_band']=pd.qcut(p,4,labels=['Low','Lower-mid','Upper-mid','High'])
    d['discount_band']=pd.cut(d.discount_percentage,[0,10,20,30,40,50],include_lowest=True)
    d['discount_band']=d.discount_band.astype(str).replace('nan',None)
    d['is_outlier']=False
    for c in ['quantity_sold','purchase_frequency_clean','selling_price_clean']:
        threshold=d[c].quantile(.99); flag=d[c]>threshold; d['is_outlier'] |= flag.fillna(False); record(f'{c} above 99th percentile ({threshold:.2f})',flag.sum())
        if c!='selling_price_clean': d[c.replace('_clean','')+'_capped']=d[c].astype(float).clip(upper=threshold)
    record('Derived analysis fields',len(d)); record('Rows retained',len(d))
    return d,pd.DataFrame(log)
