import plotly.express as px
import streamlit as st
from src.config import *
def show(fig):
    fig.update_layout(template='plotly_white',height=390,margin=dict(l=20,r=20,t=55,b=30),font_color=NAVY,colorway=[TEAL,NAVY,GOLD,SLATE,NEG]); st.plotly_chart(fig,use_container_width=True)
def bar(d,c,v,agg='sum'):
    a=d.groupby(c,observed=True)[v].agg(agg).dropna().sort_values(ascending=False).reset_index(); show(px.bar(a,x=c,y=v,title=f'{label(v)} by {label(c)} ({agg})',labels={c:label(c),v:label(v)},color_discrete_sequence=[TEAL]))
def hist(d,c,log=False): show(px.histogram(d,x=c,nbins=40,title=f'Distribution of {label(c)}',labels={c:label(c)},log_y=log,color_discrete_sequence=[TEAL]))
def scatter(d,x,y,color=None,size=None,line=False):
    cols=list(dict.fromkeys([x,y]+([color] if color else [])+([size] if size else []))); a=d[cols].dropna().copy();
    if a.empty: st.info("No complete records for this chart."); return
    for col in [x,y]+([size] if size else []): a[col]=a[col].astype(float)
    a=a.sample(min(len(a),12000),random_state=42); fig=px.scatter(a,x=x,y=y,color=color,size=size,title=f'{label(y)} vs {label(x)}',labels={c:label(c) for c in cols},opacity=.45,color_discrete_sequence=[TEAL,NAVY,GOLD,SLATE,NEG]);
    if line and len(a):
        lo=min(a[x].min(),a[y].min()); hi=max(a[x].max(),a[y].max()); fig.add_shape(type='line',x0=lo,y0=lo,x1=hi,y1=hi,line=dict(color=GOLD,dash='dash'))
    show(fig); st.caption(f'{len(a):,} complete records shown (sampled if above 12,000).')
def box(d,x,y): show(px.box(d,x=x,y=y,points=False,title=f'{label(y)} by {label(x)}',labels={x:label(x),y:label(y)},color_discrete_sequence=[TEAL]))
def heat(a,title,correlation=False):
    import plotly.graph_objects as go
    show(go.Figure(go.Heatmap(z=a.to_numpy(dtype=float),x=[label(str(x)) for x in a.columns],y=[label(str(x)) for x in a.index],colorscale=[[0,NEG],[.5,'#F4F4F1'],[1,NAVY]] if correlation else [[0,'#F4F4F1'],[1,TEAL]],zmin=-1 if correlation else None,zmax=1 if correlation else None)).update_layout(title=title))
