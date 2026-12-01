import streamlit as st
import pandas as pd
import plotly.express as px
from scipy.stats import ttest_ind
from src.data_loader import load
from src.filters import filters
from src.charts import *
from src.metrics import *

def run(page):
    st.set_page_config(page_title='Retail Threads | '+page,layout='wide')
    full,log=load(); d,rev=filters(full)
    st.title(page); st.caption('Retail Threads · MDS202605 · Supplied dataset, no transaction dates provided')
    st.caption('Currency assumed INR. Recorded sales and computed revenue do not reconcile. Missing values are excluded only where needed; averages use valid observations.')
    if d.empty and page!='Data Quality': st.warning('No rows match these filters. Try widening them.'); return
    if page=='Overview':
        for i,(k,v) in enumerate(kpis(d,rev).items()):
            if i%4==0: cols=st.columns(4)
            cols[i%4].metric(k,('₹' if k in ['Revenue','Average price'] else '')+f'{v:,.0f}' if k in ['Records','Revenue'] else f'{v:,.2f}')
        bar(d,'product_category','quantity_sold','count'); bar(d,'season',rev); bar(d,'brand',rev)
        st.info('Compare category counts before interpreting revenue. Price-band medians and correlation sensitivity are explored on the Pricing and Correlation pages. Recorded sales are not validated revenue.')
    elif page=='Product Performance':
        v=st.radio('Metric',[rev,'quantity_sold'],format_func=label,horizontal=True)
        for c in ['product_category','brand','product_name','gender','size','color']: bar(d,c,v)
        heat(d.pivot_table(index='product_category',columns='season',values=v,aggfunc='sum',observed=True),'Category × season')
        a=d.groupby(['product_category','brand','product_name'],observed=True)[v].sum().reset_index(); a=a[a[v]>0]
        if len(a): show(px.treemap(a,path=['product_category','brand','product_name'],values=v,title='Positive aggregate values by category, brand and product'))
        st.dataframe(a.sort_values(v,ascending=False),hide_index=True)
    elif page=='Pricing and Margin':
        logscale=st.checkbox('Log frequency axis'); hist(d,'selling_price_clean',logscale); hist(d,'cost_price_clean',logscale); scatter(d,'cost_price_clean','selling_price_clean',line=True)
        for c in ['product_category','brand']: box(d,c,'margin_pct')
        box(d,'price_band','quantity_sold'); st.dataframe(d.groupby('price_band',observed=True).quantity_sold.median());
        for v in ['quantity_sold','return_rate','margin_pct']: bar(d,'discount_band',v,'mean')
        st.info(f'{100*d.is_below_cost.mean():.2f}% of valid price/cost pairs are below cost. Negative margins are retained; this is pre-discount unit margin.')
    elif page=='Customer Behaviour':
        hist(d,'customer_age'); hist(d,'purchase_frequency_clean')
        for c in ['age_group','customer_type']:
            for v in [rev,'quantity_sold','return_rate']: bar(d,c,v,'mean')
        bar(d,'payment_method','quantity_sold','count'); heat(d.pivot_table(index='payment_method',columns='customer_type',values='quantity_sold',aggfunc='count',observed=True),'Payment method × customer type'); heat(d.pivot_table(index='gender',columns='product_category',values='quantity_sold',aggfunc='sum',observed=True),'Gender × category units'); scatter(d,'purchase_frequency_clean','quantity_sold'); scatter(d[~d.is_outlier],'purchase_frequency_clean','quantity_sold')
    elif page=='Operations':
        for c in ['product_category','brand','season','discount_band']: bar(d,c,'return_rate','mean')
        scatter(d,'stock_availability','quantity_sold'); hist(d,'store_rating'); scatter(d,'store_rating','return_rate'); scatter(d,'store_rating',rev)
        a=d.groupby(['brand','product_name'],observed=True).agg(return_rate=('return_rate','mean'),rating=('store_rating','mean'),records=('return_rate','size')); st.subheader('Watch list'); st.dataframe(a[(a.records>=20)&(a.return_rate>=d.return_rate.mean())&(a.rating<=d.store_rating.mean())].sort_values('return_rate',ascending=False))
    elif page=='Segment Comparison':
        segments=[]
        for name,col in zip(['A','B'],st.columns(2)):
            with col:
                st.subheader('Segment '+name); a=d
                for c in ['gender','season','customer_type','product_category','brand']:
                    v=st.selectbox(label(c),['All']+sorted(full[c].unique().tolist()),key=name+c)
                    if v!='All': a=a[a[c]==v]
                segments.append(a)
        a,b=segments; table=pd.DataFrame({'A':kpis(a,rev),'B':kpis(b,rev)}); table['A − B']=table.A-table.B; st.dataframe(table)
        if len(a.index.intersection(b.index)): st.info('Segments overlap; independent-sample significance test is not appropriate.')
        elif a[rev].count()>1 and b[rev].count()>1: st.write(f'Welch test for mean revenue per record: p = {ttest_ind(a[rev].dropna(),b[rev].dropna(),equal_var=False).pvalue:.4g}. Small p-values indicate evidence of different means under independent sampling, not causation.')
    elif page=='Correlation Explorer':
        method=st.radio('Method',['pearson','spearman'],horizontal=True); a=d[NUM].astype(float).corr(method=method); heat(a,'Correlation matrix',True); st.dataframe(a.round(3)); st.caption('Near zero means little linear (Pearson) or monotonic (Spearman) association. Correlation is not causation.')
        x=st.selectbox('X',NUM,format_func=label); y=st.selectbox('Y',NUM,index=3,format_func=label); c=st.selectbox('Colour',[None,'product_category','customer_type','season']); size=st.selectbox('Size',[None,'quantity_sold','stock_availability']); scatter(d,x,y,c,size); st.subheader('Component 1 findings revisited'); st.dataframe(correlations(d),hide_index=True)
    elif page=='Data Quality':
        st.caption('Quality checks describe the full dataset, independent of filters.'); original=full.iloc[:,:20]; missing=original.isna().sum().rename('Missing').reset_index(names='Column'); show(px.bar(missing,x='Column',y='Missing',title='Missing values by original column')); st.dataframe(missing); st.dataframe(log,hide_index=True)
        n,m=reconciliation(full); st.write(f'Revenue reconciliation: {m:,} / {n:,} eligible records match within ₹1.'); st.write(f'Negative recorded sales: {(full.total_sales<0).sum():,}; below-cost pairs: {full.is_below_cost.sum():,}; outlier flags: {full.is_outlier.sum():,}.'); st.dataframe(full.groupby('sales_category',observed=True).total_sales.agg(['min','max','mean'])); st.write('Product names and categories are supplied labels and may disagree. Sales category is not a validated revenue bucket. No records dropped or imputed.'); st.download_button('Download cleaned CSV',full.to_csv(index=False).encode(),'cleaned_clothing.csv','text/csv')
