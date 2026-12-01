NAVY='#203864'; TEAL='#2A7F86'; GOLD='#C9973A'; SLATE='#5C677D'; GRID='#D9E0E6'; NEG='#B86B5E'
NUM=['selling_price_clean','cost_price_clean','discount_percentage','quantity_sold','total_sales','purchase_frequency_clean','stock_availability','return_rate','customer_age','store_rating']
def label(c): return c.replace('_clean','').replace('_',' ').title()
