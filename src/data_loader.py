from pathlib import Path
import pandas as pd
import streamlit as st
from src.cleaning import clean

@st.cache_data
def load():
    raw=pd.read_csv(Path(__file__).resolve().parents[1]/'data/raw/Multiclass_Clothing_Sales_Dataset.csv')
    return clean(raw)
