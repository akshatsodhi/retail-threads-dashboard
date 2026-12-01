import streamlit as st
from src.config import label
FIELDS=['product_category','brand','gender','season','customer_type','payment_method','size']
def filters(d):
    with st.sidebar:
        st.header('Filters')
        if st.button('Reset filters'):
            for k in list(st.session_state):
                if k.startswith('global_'): del st.session_state[k]
        out=d
        for c in FIELDS:
            options=sorted(d[c].dropna().unique().tolist()); k='global_'+c
            chosen=st.multiselect(label(c),options,key=k)
            if chosen: out=out[out[c].isin(chosen)]
        for c in ['customer_age','selling_price_clean']:
            lo,hi=float(d[c].min()),float(d[c].max()); r=st.slider(label(c),(lo),hi,(lo,hi),key='global_'+c)
            if r!=(lo,hi): out=out[out[c].between(*r)]
        exclude=st.checkbox('Exclude extreme outliers',key='global_outliers')
        if exclude: out=out[~out.is_outlier]
        rev=st.radio('Revenue basis',['total_sales','computed_revenue'],format_func=label,key='global_revenue')
        st.caption(f'{len(out):,} of {len(d):,} records selected')
    return out,rev
