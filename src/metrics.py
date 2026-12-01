import pandas as pd
import numpy as np

def kpis(d,rev):
    return {'Records':len(d),'Revenue':d[rev].sum(min_count=1),'Average price':d.selling_price_clean.mean(),'Average discount (%)':d.discount_percentage.mean(),'Average margin (%)':d.margin_pct.mean(),'Average return (%)':d.return_rate.mean(),'Average rating':d.store_rating.mean(),'Below cost (%)':100*d.is_below_cost.mean()}
def reconciliation(d):
    a=d.dropna(subset=['computed_revenue','total_sales']); return len(a),int(np.isclose(a.computed_revenue,a.total_sales,atol=1,rtol=0).sum())
def correlations(d):
    pairs=[('selling_price_clean','quantity_sold'),('quantity_sold','purchase_frequency_clean')]; rows=[]
    for x,y in pairs:
        for name,a in [('All',d),('Without extremes',d[~d.is_outlier])]:
            rows.append({'Pair':x+' / '+y,'Scope':name,'Pearson':a[x].corr(a[y]),'Spearman':a[x].corr(a[y],method='spearman')})
    return pd.DataFrame(rows)
