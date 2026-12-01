# Decisions
- Preserve all rows and original numeric values. Use separate cleaned columns for invalid prices and non-positive purchase frequency.
- Assume INR for display; currency not verified. Unit margin is pre-discount and margin percentage uses selling price as denominator.
- Flag the union of upper 99th percentile thresholds; retain originals. Quantiles are computed on the full dataset.
- No imputation; chart aggregations exclude missing values as needed. Default range filters retain missing values until narrowed.
- Recorded revenue is not validated. Computed revenue applies the supplied discount formula and is not a verified accounting measure.
- Do not repair product-category mismatches. Segment tests are skipped when segments overlap.
- Raw CSV bundled for easy cloud deployment (under GitHub's individual file limit). Processed CSV is available through the app rather than bundled as a duplicate.
