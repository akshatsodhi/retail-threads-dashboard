from pathlib import Path
import pandas as pd
from src.cleaning import clean

def test_pipeline():
    raw=pd.read_csv(Path(__file__).resolve().parents[1]/'data/raw/Multiclass_Clothing_Sales_Dataset.csv')
    d,log=clean(raw)
    assert len(d)==len(raw)
    assert d.loc[d.price_invalid,'selling_price_clean'].isna().all()
    assert d.loc[d.cost_invalid,'cost_price_clean'].isna().all()
    pd.testing.assert_series_equal(d.unit_margin,d.selling_price_clean-d.cost_price_clean,check_names=False)
    assert (d.loc[d.customer_age.eq(24),'age_group']=='18–24').all()
    assert (d.loc[d.customer_age.eq(25),'age_group']=='25–34').all()
    pd.testing.assert_series_equal(d.total_sales,raw.Total_Sales,check_names=False)
