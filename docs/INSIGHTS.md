# Findings

Category counts:

product_category
Athleisure          20187
Bottoms             20082
Tops                20018
Traditional Wear    19981
Outerwear           19732

Median quantity by price band:

price_band
Low          5.0
Lower-mid    5.0
Upper-mid    5.0
High         5.0

Correlation sensitivity:

                                    Pair            Scope   Pearson  Spearman
     selling_price_clean / quantity_sold              All  0.549054  0.008071
     selling_price_clean / quantity_sold Without extremes -0.001797 -0.001381
quantity_sold / purchase_frequency_clean              All  0.695060  0.012326
quantity_sold / purchase_frequency_clean Without extremes  0.003639  0.003146

The original positive Pearson correlations should not be interpreted as causal. Rank correlations are close to zero. Extreme observations explain much of the apparent association.

22.07% of valid price/cost pairs are below cost. Average return rate is 14.96% and average rating is 4.00. Neither figure establishes an operational cause. Recorded and computed revenue are inconsistent; obtain transaction-level definitions before relying on revenue.
