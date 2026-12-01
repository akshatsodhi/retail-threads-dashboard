# Data quality

100,000 rows and 20 original columns. No duplicates. No rows removed.

                                               Action  Affected rows
                             Standardise column names         100000
                         Standardise product_category              0
                                    Standardise brand           5036
                             Standardise product_name              0
                                   Standardise gender              0
                                     Standardise size              0
                                    Standardise color              0
                                   Standardise season              0
                           Standardise payment_method              0
                            Standardise customer_type              0
                           Standardise sales_category              0
                                Missing selling_price           5000
                          Missing discount_percentage           5000
                           Missing stock_availability           5000
                                 Missing customer_age           5000
                                 Missing store_rating           5000
                                Invalid selling_price            133
                                   Invalid cost_price            589
                           Invalid purchase_frequency           2304
           quantity_sold above 99th percentile (9.00)            300
purchase_frequency_clean above 99th percentile (4.46)            977
  selling_price_clean above 99th percentile (2786.33)            949
                              Derived analysis fields         100000
                                        Rows retained         100000

Revenue matches within INR 1: (90126, 0) (eligible, matches). Negative recorded sales: 654.

Sales labels overlap in recorded revenue ranges:

                         min            max
sales_category                             
High Sales     -34378.974532  129463.788062
Low Sales      -29851.260985  141640.191523
Medium Sales   -37155.408729  134648.382069

Product and category labels are retained despite inconsistencies. Missingness indicator correlations:

                     Selling_Price  Discount_Percentage  Stock_Availability  Customer_Age  Store_Rating
Selling_Price             1.000000             0.000842            0.000842 -4.000000e-03 -4.842105e-03
Discount_Percentage       0.000842             1.000000           -0.001263 -3.368421e-03 -4.210526e-04
Stock_Availability        0.000842            -0.001263            1.000000 -7.578947e-03  1.473684e-03
Customer_Age             -0.004000            -0.003368           -0.007579  1.000000e+00 -1.963470e-17
Store_Rating             -0.004842            -0.000421            0.001474 -1.963470e-17  1.000000e+00
Small correlations do not establish random missingness.
